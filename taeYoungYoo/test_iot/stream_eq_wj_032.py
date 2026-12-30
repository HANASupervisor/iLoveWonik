#!/usr/bin/env python3
"""3초 간격 센서 시뮬레이션 및 모델 추론. JSONL 출력과 선택적 HTTP POST."""
import argparse
import json
import math
import os
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

import joblib
import pandas as pd

# 기존 train_sensor_failure.py의 import 호환성을 유지한다.
from sensor_source import (FEATURES, SENSORS, CENTRAL_90_Z, sample_sensors,
                           RandomSensorSource, DemoSensorSource, NORMAL_SNAPSHOTS)

DEFAULT_MODEL = Path(__file__).resolve().with_name('sensor_failure.joblib')
BASELINE = {
    'equipment_code': 'EQ-WJ-032',
    'equipment_type': '절단',
    'daily_runtime_hours': 17.1,
    'daily_production_ea': 524,
}


class FailurePredictor:
    """센서 공급 방식과 무관하게 기존 모델 및 임계값으로 추론한다."""
    def __init__(self, bundle):
        self.model = bundle['model']
        self.threshold = float(bundle['threshold'])
        self.failure_index = list(self.model.classes_).index(1)
        self.feature_order = list(self.model.feature_names_in_)

    def predict(self, sensors):
        # 모델 학습 당시의 컬럼명과 순서를 그대로 사용한다.
        inputs = pd.DataFrame(
            [{name: sensors[FEATURES[name]] for name in self.feature_order}],
            columns=self.feature_order,
        )
        score = float(self.model.predict_proba(inputs)[0, self.failure_index])
        failure = score >= self.threshold
        return {
            'failure_predicted': failure,
            'label': '고장' if failure else '정상',
            'failure_score': score,
            'threshold': self.threshold,
        }


def build_event(sensors, scenario, prediction, run_id, sequence):
    """기존 JSON 구조를 유지하고 실행 회차 및 이벤트 추적 필드를 추가한다."""
    return {
        'event_id': str(uuid.uuid4()),
        'run_id': run_id,
        'process_id': os.getpid(),
        'sequence': sequence,
        'timestamp': datetime.now(timezone.utc).isoformat(timespec='milliseconds'),
        'synthetic': True,
        'scenario': scenario,
        **BASELINE,
        'sensors': sensors,
        'prediction': prediction,
    }


def publish_event(event, api_url=None, timeout=2.0):
    """이벤트당 JSONL 1줄 출력. URL 지정 시 같은 이벤트를 HTTP POST 1회 전송."""
    payload = json.dumps(event, ensure_ascii=False, allow_nan=False)
    print(payload, flush=True)
    if api_url:
        request = Request(api_url, data=payload.encode('utf-8'),
                          headers={'Content-Type': 'application/json'}, method='POST')
        # 실패 시 예외를 전파하여 종료한다. 자동 재전송으로 인한 중복을 피한다.
        with urlopen(request, timeout=timeout) as response:
            response.read()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', type=Path, default=DEFAULT_MODEL)
    parser.add_argument('--mode', choices=['random', 'demo'], default='random')
    parser.add_argument('--interval', type=float, default=3)
    parser.add_argument('--count', type=int)
    parser.add_argument('--seed', type=int)
    parser.add_argument('--failure-at', type=int, default=None,
                        help='random 모드 고장 주입 번호 (기본 6, 0은 비활성화)')
    parser.add_argument('--api-url', help='선택적 센서 이벤트 수신 API URL')
    parser.add_argument('--timeout', type=float, default=2.0)
    args = parser.parse_args()
    if not math.isfinite(args.interval) or args.interval <= 0:
        parser.error('--interval must be a positive finite number')
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error('--timeout must be a positive finite number')
    if args.count is not None and args.count < 1:
        parser.error('--count must be at least 1')
    if args.failure_at is not None and args.failure_at < 0:
        parser.error('--failure-at must be nonnegative')
    if args.mode == 'demo' and args.failure_at is not None:
        parser.error('--failure-at is only available in random mode')
    if not args.model.is_file():
        parser.error(f'model file not found: {args.model}')

    # 신뢰할 수 있는 로컬 학습 모델만 불러온다.
    bundle = joblib.load(args.model)
    if not isinstance(bundle, dict) or bundle.get('target') != '고장발생여부':
        parser.error('use the model produced by train_sensor_failure.py')
    predictor = FailurePredictor(bundle)
    if args.mode == 'demo':
        source = DemoSensorSource(bundle['demo_sensors'])
        # 시연 전에 실제 모델로 모든 고정 입력을 확인한다.
        # 모델이 바뀌어 예상 판정과 다르면 결과를 조작하지 않고 중단한다.
        if any(predictor.predict(row)['failure_predicted'] for row in NORMAL_SNAPSHOTS):
            parser.error('demo normal snapshots do not match the current model')
        if not predictor.predict(bundle['demo_sensors'])['failure_predicted']:
            parser.error('demo failure snapshot does not reach the threshold')
    else:
        source = RandomSensorSource(args.seed, bundle['demo_sensors'],
                                    6 if args.failure_at is None else args.failure_at)

    run_id = str(uuid.uuid4())
    emitted = 0
    deadline = time.monotonic()
    while True:
        sequence = emitted + 1
        # 공급 모듈만 교체되며, 추론/JSON 출력/API 전송 로직은 동일하다.
        sensors, scenario = source.get_snapshot(sequence)
        prediction = predictor.predict(sensors)
        event = build_event(sensors, scenario, prediction, run_id, sequence)
        publish_event(event, args.api_url, args.timeout)
        emitted += 1
        if emitted == args.count:
            return
        # 처리 시간을 포함해 예정 주기를 유지하고, 지연된 슬롯은 건너뛴다.
        deadline += args.interval
        now = time.monotonic()
        if deadline < now:
            deadline += math.ceil((now - deadline) / args.interval) * args.interval
        time.sleep(max(0, deadline - time.monotonic()))


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
