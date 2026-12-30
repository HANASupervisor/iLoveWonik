# FashionMNIST CNN 이미지 분류 프로젝트

## 1. Project Overview

FashionMNIST 데이터셋을 이용하여 CNN 이미지 분류 모델을 학습하고 평가한 뒤, 모델을 저장하고 다시 불러와 단일 이미지에 대해 추론하는 End to End 딥러닝 프로젝트입니다.

28×28 크기의 흑백 의류 이미지를 10개 클래스로 분류하는 것을 목표로 합니다. 데이터 준비부터 학습, 평가, 정답·오답 분석, 모델 저장 및 복원, 단일 이미지 추론까지 전체 과정을 구현합니다.

> 아래 모델 구조와 학습 설정은 실습 가이드의 기본 코드를 기준으로 작성했습니다. 실제 코드에서 변경한 내용이 있다면 수정하고, 실행 결과의 빈칸은 직접 확인한 값으로 입력하세요.

## 2. Dataset

| 항목 | 내용 |
|---|---|
| 데이터셋 | FashionMNIST |
| 학습 데이터 | 60,000장 |
| 테스트 데이터 | 10,000장 |
| 이미지 크기 | 28 × 28 |
| 채널 수 | 1채널, 흑백 |
| 클래스 수 | 10개 |
| 전처리 | transforms.ToTensor() |
| 이미지 배치 Shape | [B, 1, 28, 28] |
| 정답 배치 Shape | [B] |

`ToTensor()`를 사용하여 이미지의 픽셀값을 0~255에서 0~1 범위의 실수 Tensor로 변환합니다.

학습 DataLoader에는 `shuffle=True`를 적용하여 학습 순서를 섞고, 테스트 DataLoader에는 `shuffle=False`를 적용하여 일정한 순서로 평가합니다.

| Label | Class |
|---|---|
| 0 | T-shirt/top |
| 1 | Trouser |
| 2 | Pullover |
| 3 | Dress |
| 4 | Coat |
| 5 | Sandal |
| 6 | Shirt |
| 7 | Sneaker |
| 8 | Bag |
| 9 | Ankle boot |

## 3. Model

`nn.Module`을 상속한 CNN 모델을 사용합니다. Conv2d, ReLU, MaxPool2d로 이미지의 특징을 추출하고, Flatten과 Linear로 클래스를 분류합니다.

| 단계 | 구성 | Output Shape |
|---|---|---|
| 입력 | 흑백 이미지 배치 | [B, 1, 28, 28] |
| 특징 추출 1 | Conv2d(1, 16, kernel_size=3, padding=1) → ReLU | [B, 16, 28, 28] |
| 다운샘플링 1 | MaxPool2d(2) | [B, 16, 14, 14] |
| 특징 추출 2 | Conv2d(16, 32, kernel_size=3, padding=1) → ReLU | [B, 32, 14, 14] |
| 다운샘플링 2 | MaxPool2d(2) | [B, 32, 7, 7] |
| 펼치기 | Flatten | [B, 1568] |
| 분류 1 | Linear(1568, 128) → ReLU | [B, 128] |
| 분류 2 | Linear(128, 10) | [B, 10] |

두 번의 Pooling을 거치면 이미지의 높이와 너비가 28 → 14 → 7로 줄어듭니다. 마지막 특징 맵의 채널 수가 32이므로 첫 번째 Linear의 `in_features`는 **32 × 7 × 7 = 1568**입니다.

모델의 출력은 클래스별 점수인 logits입니다. CrossEntropyLoss에 logits를 직접 전달하므로 모델 마지막에 Softmax를 추가하지 않습니다.

## 4. Training

| 항목 | 설정값 |
|---|---|
| Loss Function | CrossEntropyLoss |
| Optimizer | Adam |
| Learning Rate | 0.001 |
| Epoch | 5 |
| Batch Size | 64 |
| Random Seed | 42 |
| Device | CUDA → MPS → CPU 순으로 사용 가능한 장치 선택 |

각 배치에서 다음 순서로 학습합니다.

1. `optimizer.zero_grad()`: 이전 배치의 기울기 초기화
2. `model(images)`: Forward를 통해 logits 계산
3. `criterion(outputs, labels)`: Loss 계산
4. `loss.backward()`: 역전파를 통해 기울기 계산
5. `optimizer.step()`: 모델 파라미터 갱신

파라미터는 Epoch 종료 시 한 번이 아니라 **각 배치마다 갱신**됩니다.

Epoch 평균 Loss는 각 배치의 평균 Loss에 실제 배치 크기를 곱해 누적한 후 전체 학습 샘플 수로 나누어 계산합니다. 계산 결과를 `loss_history`에 저장하고 그래프로 시각화합니다.

## 5. Evaluation

학습에 사용하지 않은 테스트 데이터 10,000장으로 모델을 평가합니다.

- `model.eval()`로 평가 모드로 전환합니다.
- `torch.no_grad()`로 기울기 계산을 비활성화합니다.
- `outputs.argmax(dim=1)`로 각 이미지에서 점수가 가장 높은 클래스를 선택합니다.
- 예측값과 실제 정답을 비교하여 Test Accuracy를 계산합니다.

**Test Accuracy(%) = 정답 예측 수 ÷ 전체 테스트 이미지 수 × 100**

| 평가 항목 | 실제 실행 결과 |
|---|---|
| Final Training Loss | [실행 후 입력] |
| Test Accuracy | [실행 후 입력] % |

## 6. Save and Load

학습된 모델의 `state_dict`를 다음 파일에 저장합니다.

```text
outputs/fashion_cnn.pth
```

저장할 때는 `torch.save(model.state_dict(), checkpoint_path)`를 사용합니다. 복원할 때는 동일한 구조의 새 모델을 생성하고, `torch.load(..., map_location=device, weights_only=True)`로 가중치를 읽어 `load_state_dict()`에 전달합니다.

복원한 모델을 평가 모드로 전환한 뒤 동일한 입력 이미지에 대한 저장 전후 Prediction을 비교합니다. 같은 구조와 가중치가 정상적으로 복원되었다면 동일한 예측 결과가 나와야 합니다.

| 확인 항목 | 실제 실행 결과 |
|---|---|
| Save/Load Prediction Match | [실행 후 True/False 입력] |

## 7. Inference

저장된 모델을 불러와 테스트 데이터셋의 이미지 한 장을 추론합니다. 이 이미지는 학습용 데이터에 포함되지 않은 이미지입니다.

1. `ToTensor()`로 전처리한 단일 이미지를 준비합니다.
2. `unsqueeze(0)`으로 배치 차원을 추가합니다.
3. 이미지를 모델과 동일한 Device로 이동합니다.
4. 평가 모드와 `torch.no_grad()`에서 모델을 실행합니다.
5. 가장 높은 점수의 클래스를 Prediction으로 선택합니다.

| 항목 | Shape |
|---|---|
| 단일 이미지 | [1, 28, 28] |
| 모델 입력 | [1, 1, 28, 28] |
| 모델 출력 | [1, 10] |

추론에서 클래스별 확률 형태의 점수가 필요할 때는 Softmax를 적용합니다. 실제 정답인 Actual과 모델의 Prediction을 비교하여 결과를 확인합니다.

| 항목 | 실제 실행 결과 |
|---|---|
| Actual | [실제 클래스 입력] |
| Prediction | [예측 클래스 입력] |

## 8. Results

### Training Loss

![Training Loss Curve](outputs/loss_curve.png)

- 첫 Epoch Loss: [실행 후 입력]
- 마지막 Epoch Loss: [실행 후 입력]
- 변화 해석: [Loss가 감소했는지, 증가하거나 정체된 구간이 있는지 작성]

Training Loss 감소는 학습 데이터에 대한 오차가 줄었음을 의미합니다. 이것만으로 새로운 데이터에 대한 성능까지 좋아졌다고 단정할 수는 없습니다.

### Correct Prediction

![Correct Prediction](outputs/prediction_correct.png)

| Actual | Prediction | 해석 |
|---|---|---|
| [실제 클래스] | [예측 클래스] | [이미지의 어떤 형태나 특징이 분류에 도움이 되었을지 작성] |

### Wrong Prediction

![Wrong Prediction](outputs/prediction_wrong.png)

| Actual | Prediction | 해석 |
|---|---|---|
| [실제 클래스] | [예측 클래스] | [두 클래스에서 혼동할 만한 윤곽이나 형태를 관찰하여 작성] |

오답 분석은 모델이 어떤 클래스를 혼동하는지 확인하기 위한 과정입니다. 이미지의 시각적 공통점을 설명할 수 있지만, 그것이 모델의 실제 판단 원인이라고 확정할 수는 없습니다.

### 한계 및 개선 방향

Test Accuracy와 Training Loss만으로 클래스별 성능이나 과적합 여부를 충분히 파악하기는 어렵습니다. 혼동행렬과 클래스별 Precision·Recall을 추가로 확인하고, 학습 데이터에서 검증 데이터를 분리하여 일반화 성능을 점검할 수 있습니다.

추가 실험에서는 Learning Rate 등 하나의 조건만 변경하여 결과를 비교합니다. 하이퍼파라미터 선택에는 검증 데이터를 사용하고, 테스트 데이터는 최종 평가에 사용합니다.

## 9. How to Run

### 프로젝트 구조

```text
fashion_cnn_이름/
├── model.py
├── train.py
├── inference.py
├── requirements.txt
├── README.md
├── data/
└── outputs/
    ├── fashion_cnn.pth
    ├── loss_curve.png
    ├── prediction_correct.png
    ├── prediction_wrong.png
    └── metrics.json
```

`data`와 `outputs`는 코드 실행 중 생성됩니다. 모든 명령은 프로젝트 루트 폴더에서 실행합니다.

### 실행 환경

필요 패키지는 `torch`, `torchvision`, `matplotlib`, `numpy`, `pillow`입니다. 실제 사용한 환경은 다음 표에 기록합니다.

| 항목 | 사용 환경 |
|---|---|
| 운영체제 | [입력] |
| Python | [버전 입력] |
| PyTorch / torchvision | [버전 입력] |
| Device | [CUDA / MPS / CPU 입력] |

### 환경 준비

```bash
python -m venv .venv
```

Windows PowerShell에서 가상환경 활성화:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux에서 가상환경 활성화:

```bash
source .venv/bin/activate
```

패키지 설치:

```bash
python -m pip install -r requirements.txt
```

### 모델 구조 확인

```bash
python model.py
```

예상 Shape는 Input `(8, 1, 28, 28)`, Output `(8, 10)`입니다.

### 학습 및 평가

```bash
python train.py
```

Epoch별 Loss, Test Accuracy, 저장 전후 Prediction 일치 여부를 확인합니다. `outputs` 폴더의 가중치, 결과 이미지, `metrics.json`이 생성되었는지 확인하고 실제 결과를 README에 기록합니다.

### 단일 이미지 추론

```bash
python inference.py
```

저장된 모델을 불러와 단일 이미지의 Actual과 Prediction을 확인합니다.

## 10. 제출 전 확인

- [ ] 최소 3 Epoch 이상 학습했다.
- [ ] README의 모델 구조와 학습 설정이 실제 코드와 일치한다.
- [ ] 실제 Loss와 Test Accuracy를 README에 기록했다.
- [ ] 정답과 오답 이미지를 각각 한 개 이상 저장하고 해석을 작성했다.
- [ ] fashion_cnn.pth를 저장했다.
- [ ] 저장 전후 Prediction 일치 여부를 확인했다.
- [ ] 단일 이미지 추론을 실행했다.
- [ ] 결과 이미지가 정상적으로 표시된다.
- [ ] 프로젝트 폴더 이름을 fashion_cnn_이름 형식으로 정리했다.

### 실행 중 발생한 오류와 해결 방법

[실제 발생한 오류와 해결 방법을 작성하세요. 오류가 없었다면 '없음'으로 기록하세요.]
