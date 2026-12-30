# NLP 9일 종합실습 교육생 기초 자료

## 1 프로젝트 목표

제공된 문장을 세 가지 문의 유형으로 분류합니다. 데이터를 확인하고 텍스트를 전처리한 뒤 기준 모델을 학습합니다. Validation 지표와 오분류를 분석하고, 한 가지 이상 개선을 시도한 다음 최종 모델로 새 문장을 분류합니다. 정확도 수치만으로 평가하지 않으며 선택과 개선의 근거를 기록합니다.

이 묶음은 **실습 시작 자료**입니다. 완성 모델, 완성 코드, 예측 결과, 지표 정답을 포함하지 않습니다.

## 2 제공 자료와 데이터

| 파일 | 용도 |
| --- | --- |
| `data/sample_intents.csv` | 실행 및 평가 연습용 예제 문장 75건 |
| `src/starter.py` | Checkpoint별 TODO와 함수 자리 |
| `templates/report_template.md` | 결과와 분석 기록 양식 |
| `templates/error_analysis_template.csv` | 오류 분석 파일의 컬럼 예시 |
| `requirements.txt` | 필요한 기본 패키지 |

CSV는 UTF-8이며 첫 줄은 `text,label`입니다. 빈 컬럼명이나 추가 index 컬럼은 없습니다. 다음 label을 사용합니다.

| label | 의미 | 예시 |
| --- | --- | --- |
| `일정문의` | 강의 날짜, 시간, 기간, 수업 일정 | 강의는 언제 시작하나요 |
| `결제문의` | 수강료, 결제 수단, 영수증, 환불 | 결제 영수증을 발급받고 싶습니다 |
| `기술지원` | 계정, 로그인, 영상, 파일, 접속 오류 | 사이트에 로그인이 되지 않아요 |

각 class에 25건씩 들어 있습니다. 실습에서 class별 분포를 직접 검산하십시오. 이 CSV는 교육용으로 만든 작은 예시이므로 성능 점수를 일반화하지 마십시오. 강사가 다른 평가 데이터를 제공하면 그 파일과 label 설명을 우선 적용합니다.

## 3 PyCharm 환경 준비

1. 압축 해제 후 `nlp_student_materials` 폴더를 PyCharm에서 엽니다.
2. 프로젝트 전용 Python 인터프리터를 선택합니다. Python 3.10 이상을 권장합니다.
3. PyCharm Terminal에서 `python -m pip install -r requirements.txt`를 실행합니다. macOS에서 `python`이 다른 버전을 가리키면 선택한 인터프리터 경로 또는 `python3`를 사용합니다. Windows에서도 PyCharm의 선택 인터프리터와 Terminal의 Python이 같은지 확인합니다.
4. 프로젝트 루트를 Working directory로 설정합니다. `data/sample_intents.csv`는 그 위치를 기준으로 읽습니다.
5. `python src/starter.py`로 시작하고 TODO를 순서대로 채웁니다.

패키지 확인 예시:

```bash
python -c "import pandas, sklearn, joblib; print(pandas.__version__, sklearn.__version__)"
```

Windows PowerShell에서 가상환경 활성화가 제한되면 PyCharm의 선택 인터프리터를 사용하여 설치·실행하면 됩니다. 파일명을 `sklearn.py`, `pandas.py`, `numpy.py`처럼 패키지 이름과 같게 짓지 마십시오.

## 4 수행 순서와 확인 근거

| 단계 | 해야 할 일 | 남길 결과 |
| --- | --- | --- |
| 1 Dataset | 컬럼, 결측, 빈 문장, 중복, class 분포 확인 | 데이터 요약과 처리 건수 |
| 2 Pipeline | 정제 함수와 TF-IDF 표현 구성 | 전처리 선택 이유, fit 범위 |
| 3 Baseline | TF-IDF와 분류기로 기준 모델 학습 | 파라미터와 seed |
| 4 Evaluation | Validation의 Accuracy·Precision·Recall·F1·Macro F1·혼동행렬 | class별 지표 및 해석 |
| 5 Error Analysis | 오분류를 추출하고 원인을 직접 읽어 분류 | `outputs/error_analysis.csv` |
| 6 Improvement | 오류에 대응하는 변경을 적어도 1개 적용 | 변경 전후 같은 조건 비교 |
| 7 Final Model | Validation을 근거로 선택하고 `predict(text)` 완성 | 새 문장 3건 이상의 예측 |
| 8 Conclusion | 개선 결과, 선택 이유, 한계 2가지 정리 | `report.md` |

Baseline 예시는 **TF-IDF + LogisticRegression**입니다. 개선안으로 문자 n-gram, 전처리 방식 또는 분류기를 비교할 수 있습니다. 이는 예시이며 선택 이유가 중요합니다. 이전에 배운 Word2Vec·Attention 등은 수업 범위에 따라 확장 실험으로 제안할 수 있으나 이 코드 기반 실습의 필수 단계는 아닙니다.

## 5 데이터 분할과 평가 규칙

- 강사가 `train.csv`, `validation.csv`, `test.csv`를 제공하면 기존 분할을 그대로 사용합니다.
- 한 CSV만 제공하면 동일한 `random_state`로 계층화된 Train/Validation/Test 분할을 만듭니다. 이 예제에서는 60/20/20이면 각각 45/15/15건입니다.
- 정제 결과가 동일한 문장이 Train과 Validation/Test에 동시에 들어가지 않도록 확인합니다. 동일 문장에 서로 다른 label이 붙어 있으면 임의로 하나를 고르지 말고 기록하고 확인합니다.
- 전처리 중 데이터에서 통계를 학습하는 변환기(TF-IDF 등)는 **Train에만 fit**합니다. Validation/Test에는 transform 또는 predict만 적용합니다.
- 개선 전후는 같은 Validation, 같은 지표, 같은 분할로 비교합니다. Test는 최종 모델을 선택한 뒤 한 번 평가합니다.
- 결과표의 최고/최저 class는 어떤 지표를 기준으로 정했는지 적습니다. 이 실습에서는 class별 F1을 권장합니다.

## 6 Error Analysis 작성 기준

기준 모델의 Validation 오분류를 모두 추출하십시오. `text,true_label,predicted_label,error_type,cause,improvement_idea` 순서의 CSV를 제출합니다. 문장을 직접 읽고 **오류 유형·원인·개선 아이디어를 작성**하십시오. 가능한 오류 유형은 `다중 의도`, `label 모호성`, `문맥 부족`, `표현 차이`, `데이터 부족`, `전처리 문제`, `기타`입니다.

오분류가 5건 이상이면 최소 5건을 분석하고, 5건 미만이면 나온 오류를 전부 분석합니다. 예제 데이터의 특정 분할에서는 오류가 5건 미만일 수 있습니다. 오류가 없다면 그 사실과 데이터 규모·난이도의 한계를 쓰십시오. 추론으로 짐작한 원인은 확정 사실처럼 쓰지 마십시오.

## 7 제출 구조

```text
nlp_student_submission/
├── data/                 # 강사의 데이터 제출 지침에 따름
├── src/
│   ├── main.py           # 데이터부터 개선 전후 평가까지
│   └── inference.py      # 새 문장 예측. main.py에 포함해도 됨
├── outputs/
│   ├── error_analysis.csv
│   ├── model_comparison.csv
│   └── confusion_matrix.csv
├── report.md
├── README.md             # Python 버전, 설치·실행 방법, 데이터 경로
└── requirements.txt
```

최종 모델 저장 파일은 강사가 요청하는 경우에만 제출합니다. 코드에 개인 컴퓨터의 절대 경로를 넣지 말고, README에 다른 컴퓨터에서 재실행하는 명령을 적으십시오.

## 8 완료 전 체크

- [ ] 데이터를 바꿔도 CSV 컬럼명을 설정할 수 있습니다.
- [ ] 결측·중복 처리 원칙과 class 분포를 기록했습니다.
- [ ] 학습 가능한 변환기는 Train에만 fit했습니다.
- [ ] 기준 모델과 개선 모델을 동일한 Validation으로 비교했습니다.
- [ ] Macro F1과 class별 오류를 함께 설명했습니다.
- [ ] 오분류 원인은 직접 작성했고 성능이 떨어진 실험도 숨기지 않았습니다.
- [ ] 최종 추론은 학습 때와 동일한 전처리·벡터화를 사용합니다.
- [ ] `README.md`대로 PyCharm에서 다시 실행할 수 있습니다.
