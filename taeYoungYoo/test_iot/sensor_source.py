"""센서 데이터 공급 모듈: 랜덤 생성 / 고정 시연 데이터 재생."""
import math
import random
from statistics import NormalDist

SENSORS = {
    'vibration_rms_mm_s': (3.35, 0.17, 2),
    'vibration_max_mm_s': (4.54, 0.23, 2),
    'temperature_c': (35.3, 1.0, 1),
    'current_a': (41.0, 2.0, 1),
    'load_pct': (57.4, 3.0, 1),
    'air_pressure_bar': (6.02, 0.15, 2),
}
FEATURES = {
    '평균진동RMS(mm/s)': 'vibration_rms_mm_s',
    '최대진동(mm/s)': 'vibration_max_mm_s',
    '평균온도(℃)': 'temperature_c',
    '평균전류(A)': 'current_a',
    '평균부하율(%)': 'load_pct',
    '평균공압(bar)': 'air_pressure_bar',
}
CENTRAL_90_Z = NormalDist().inv_cdf(0.95)

# 기존 로그에서 정상 판정된 센서 조합. 순서는 SENSORS와 동일하다.
NORMAL_ROWS = (
    (3.33, 4.50, 35.2, 42.4, 57.0, 5.80),
    (3.41, 4.48, 35.1, 41.2, 58.1, 6.19),
    (3.46, 4.57, 34.6, 39.0, 58.1, 6.22),
    (3.36, 4.52, 35.8, 38.1, 56.5, 6.09),
    (3.50, 4.48, 35.7, 41.5, 59.7, 5.85),
    (3.45, 4.19, 34.7, 39.2, 60.0, 6.12),
    (3.14, 4.73, 34.3, 40.8, 56.5, 6.04),
)
NORMAL_SNAPSHOTS = tuple(dict(zip(SENSORS, row)) for row in NORMAL_ROWS)
DEMO_FAILURE_EVENTS = frozenset({5, 6})


def sample_sensors(rng):
    """기존 중앙 90% 절단 정규분포 기반 센서 생성 로직을 유지한다."""
    values = {}
    for name, (mean, sigma, decimals) in SENSORS.items():
        scale = 10**decimals
        lower = math.ceil((mean - CENTRAL_90_Z * sigma) * scale)
        upper = math.floor((mean + CENTRAL_90_Z * sigma) * scale)
        z = rng.gauss(0, 1)
        while abs(z) > CENTRAL_90_Z:
            z = rng.gauss(0, 1)
        rounded = round((mean + sigma * z) * scale)
        values[name] = min(max(rounded, lower), upper) / scale
    return values



class RandomSensorSource:
    """
    개발용 랜덤 센서 데이터 공급 모듈

    - 일반 센서 데이터: 절단 정규분포 기반 랜덤 생성
    - 고장 센서 데이터: 설정된 확률에 따라 고장 패턴 주입
    - 특정 순번에 고장 패턴을 주입하는 기존 기능도 유지
    """

    def __init__(
        self,
        seed,
        failure_sensors,
        failure_at=0,
        failure_probability=0.05
    ):

        # 고장 패턴 발생 확률 유효성 검사
        if not 0 <= failure_probability <= 1:
            raise ValueError(
                "failure_probability must be between 0 and 1"
            )

        # 난수 생성 객체 초기화
        self.rng = random.Random(seed)

        # 학습 모델에서 추출한 고장 센서 데이터
        self.failure_sensors = failure_sensors

        # 특정 이벤트에서 강제로 고장 패턴을 주입할 순번
        # 0이면 순번 기반 고장 주입 비활성화
        self.failure_at = failure_at

        # 랜덤 고장 패턴 발생 확률
        # 0.05 = 5%
        self.failure_probability = failure_probability

    def get_snapshot(self, sequence):

        # 1. 특정 순번에서 고장 패턴 강제 주입
        if sequence == self.failure_at:
            return (
                dict(self.failure_sensors),
                "failure_pattern"
            )

        # 2. 확률 기반 랜덤 고장 패턴 주입
        #
        # random()은 0 이상 1 미만의 난수를 생성함
        #
        # 생성된 난수가 failure_probability보다 작으면
        # 고장 센서 패턴을 반환함
        if self.rng.random() < self.failure_probability:
            return (
                dict(self.failure_sensors),
                "random_failure"
            )

        # 3. 일반 센서 데이터 랜덤 생성
        return sample_sensors(self.rng), "baseline"


class DemoSensorSource:
    """발표용: 1~4 정상, 5~6 고장 패턴, 7 이후 정상 데이터 순환."""
    def __init__(self, failure_sensors):
        self.failure_sensors = failure_sensors

    def get_snapshot(self, sequence):
        # 고장 이벤트는 실행 회차당 5, 6번에만 발생한다.
        if sequence in DEMO_FAILURE_EVENTS:
            return dict(self.failure_sensors), 'failure_pattern'
        # 고장 이벤트 두 개를 제외한 정상 데이터의 순번을 계산한다.
        index = sequence - 1 - sum(n < sequence for n in DEMO_FAILURE_EVENTS)
        return dict(NORMAL_SNAPSHOTS[index % len(NORMAL_SNAPSHOTS)]), 'baseline'
