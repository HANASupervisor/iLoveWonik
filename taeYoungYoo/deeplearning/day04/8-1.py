# Mini 실습 ① — Hidden Layer를 바꿔보자 (GPU 버전)

import time

import torch
import torch.nn as nn
import torch.optim as optim

from torchvision import datasets, transforms
from torch.utils.data import DataLoader


# =========================================================
# 1. 실험 환경 설정
# =========================================================

SEED = 42
BATCH_SIZE = 64
LEARNING_RATE = 0.001
EPOCHS = 5

# 비교할 Hidden Layer 크기
HIDDEN_SIZES = [64, 128, 256, 512]


# =========================================================
# 2. GPU 확인
# =========================================================

def get_device():
    print(f"PyTorch 버전 : {torch.__version__}")
    print(f"CUDA 버전    : {torch.version.cuda}")
    print(f"GPU 사용 가능: {torch.cuda.is_available()}")

    # GPU 실습이므로 GPU를 사용할 수 없으면 중단
    if not torch.cuda.is_available():
        raise RuntimeError(
            "GPU를 사용할 수 없습니다. "
            "CUDA 지원 PyTorch 설치와 "
            "현재 파이썬 실행 환경을 확인하세요."
        )

    device = torch.device("cuda:0")

    print(f"사용 GPU     : {torch.cuda.get_device_name(device)}")

    # 실제 GPU 연산까지 확인
    x = torch.randn(32, 32, device=device)
    _ = x @ x
    torch.cuda.synchronize(device)

    print("GPU 연산 확인 완료")

    return device


# =========================================================
# 3. MNIST Dataset / DataLoader 준비
# =========================================================

def create_loaders():
    transform = transforms.ToTensor()

    train_dataset = datasets.MNIST(
        root="./data",
        train=True,
        download=True,
        transform=transform
    )

    test_dataset = datasets.MNIST(
        root="./data",
        train=False,
        download=True,
        transform=transform
    )

    # 모델 초기화에 사용하는 난수와 데이터 순서의 난수를 분리
    # 각 Hidden Size 실험에서 동일한 배치 순서를 사용하도록 설정
    train_generator = torch.Generator()

    train_loader = DataLoader(
        train_dataset,
        batch_size=BATCH_SIZE,
        shuffle=True,
        generator=train_generator,

        # CPU → GPU 데이터 전송을 위한 메모리 설정
        pin_memory=True,

        # Windows 및 노트북 환경에서 간단하게 실행
        num_workers=0
    )

    test_loader = DataLoader(
        test_dataset,
        batch_size=BATCH_SIZE,
        shuffle=False,
        pin_memory=True,
        num_workers=0
    )

    return train_loader, test_loader, train_generator


# =========================================================
# 4. DNN Model 정의
# =========================================================

class Net(nn.Module):
    def __init__(self, hidden_size=128):
        super().__init__()

        # Input Layer → Hidden Layer
        self.fc1 = nn.Linear(
            28 * 28,
            hidden_size
        )

        self.relu = nn.ReLU()

        # Hidden Layer → Output Layer
        self.fc2 = nn.Linear(
            hidden_size,
            10
        )

    def forward(self, x):
        # [Batch, 1, 28, 28] → [Batch, 784]
        x = torch.flatten(x, start_dim=1)

        # [Batch, 784] → [Batch, Hidden]
        x = self.fc1(x)
        x = self.relu(x)

        # [Batch, Hidden] → [Batch, 10]
        x = self.fc2(x)

        # CrossEntropyLoss에 넣을 로짓 반환
        return x


# =========================================================
# 5. Parameter 수 계산
# =========================================================

def count_parameters(model):
    return sum(
        p.numel()
        for p in model.parameters()
        if p.requires_grad
    )


# =========================================================
# 6. Accuracy 계산
# =========================================================

def evaluate(model, data_loader, device):
    model.eval()

    # GPU에서 정답 개수를 누적
    correct = torch.zeros(
        (),
        dtype=torch.long,
        device=device
    )

    total = 0

    with torch.no_grad():
        for x, y in data_loader:
            # 이미지와 정답을 모두 GPU로 이동
            x = x.to(device, non_blocking=True)
            y = y.to(device, non_blocking=True)

            # GPU에서 순전파
            output = model(x)

            # 이미지마다 가장 큰 로짓의 인덱스 선택
            # [Batch, 10] → [Batch]
            predicted = torch.argmax(output, dim=1)

            correct += (predicted == y).sum()
            total += y.size(0)

    # 마지막에 한 번만 Python 숫자로 변환
    return correct.item() / total


# =========================================================
# 7. 하나의 Hidden Size를 학습하는 함수
# =========================================================

def train_model(
    hidden_size,
    train_loader,
    test_loader,
    train_generator,
    device
):
    # 실험별 난수 시드 재설정
    # 구조가 다르므로 실제 초기 가중치가 동일한 것은 아님
    torch.manual_seed(SEED)
    torch.cuda.manual_seed_all(SEED)

    # Hidden Size가 달라도 같은 데이터 순서로 학습
    train_generator.manual_seed(SEED)

    # 모델을 GPU로 이동한 다음 Optimizer 생성
    model = Net(hidden_size=hidden_size).to(device)

    criterion = nn.CrossEntropyLoss()

    # 새 모델마다 Optimizer도 새로 생성
    optimizer = optim.Adam(
        model.parameters(),
        lr=LEARNING_RATE
    )

    parameter_count = count_parameters(model)

    print()
    print("=" * 70)
    print(f"Hidden Size     : {hidden_size}")
    print(f"Model Structure : 784 → {hidden_size} → 10")
    print(f"Parameter Count : {parameter_count:,}")
    print(f"Model Device    : {next(model.parameters()).device}")
    print("=" * 70)

    loss_history = []

    # CUDA 연산 완료 후 시간 측정 시작
    torch.cuda.synchronize(device)
    start_time = time.perf_counter()

    # =====================================================
    # 8. Training Loop
    # =====================================================

    for epoch in range(EPOCHS):
        model.train()

        # 연산 그래프 없이 GPU에서 손실 누적
        total_loss = torch.zeros((), device=device)
        total_samples = 0

        for x, y in train_loader:
            # CPU → GPU 이동
            x = x.to(device, non_blocking=True)
            y = y.to(device, non_blocking=True)

            # 1. 이전 기울기 초기화
            optimizer.zero_grad(set_to_none=True)

            # 2. 순전파
            output = model(x)

            # 3. 손실 계산
            loss = criterion(output, y)

            # 4. 역전파
            loss.backward()

            # 5. 가중치 업데이트
            optimizer.step()

            # 배치 크기를 반영해 손실 합산
            # 마지막 배치는 64개보다 작을 수 있음
            batch_size = y.size(0)

            # detach(): 누적 과정에 역전파 그래프가 연결되지 않게 함
            total_loss += loss.detach() * batch_size
            total_samples += batch_size

        # 전체 샘플 수 기준 에폭 평균 손실
        avg_loss = total_loss.item() / total_samples
        loss_history.append(avg_loss)

        print(
            f"Epoch [{epoch + 1}/{EPOCHS}] "
            f"Loss: {avg_loss:.4f}"
        )

    # 비동기 GPU 연산이 끝난 후 학습 시간 계산
    torch.cuda.synchronize(device)
    training_seconds = time.perf_counter() - start_time

    # =====================================================
    # 9. Test Dataset Evaluation
    # =====================================================

    accuracy = evaluate(
        model=model,
        data_loader=test_loader,
        device=device
    )

    print(f"Test Accuracy: {accuracy * 100:.2f}%")
    print(f"학습 소요 시간: {training_seconds:.2f}초")

    return {
        "hidden_size": hidden_size,
        "parameters": parameter_count,
        "loss_history": loss_history,
        "final_loss": loss_history[-1],
        "accuracy": accuracy,
        "training_seconds": training_seconds
    }


# =========================================================
# 10. Main
# =========================================================

def main():
    print()
    print("=" * 70)
    print("MNIST Hidden Layer Size Experiment — GPU")
    print("=" * 70)

    device = get_device()

    print()
    print(f"Batch Size    : {BATCH_SIZE}")
    print(f"Learning Rate : {LEARNING_RATE}")
    print(f"Epochs        : {EPOCHS}")
    print(f"Hidden Sizes  : {HIDDEN_SIZES}")

    train_loader, test_loader, train_generator = create_loaders()

    print(f"Train Samples : {len(train_loader.dataset):,}")
    print(f"Test Samples  : {len(test_loader.dataset):,}")

    results = []

    # =====================================================
    # 11. Hidden Size 변경 실험
    # =====================================================

    for hidden_size in HIDDEN_SIZES:
        result = train_model(
            hidden_size=hidden_size,
            train_loader=train_loader,
            test_loader=test_loader,
            train_generator=train_generator,
            device=device
        )

        results.append(result)

    # =====================================================
    # 12. 최종 결과 비교
    # =====================================================

    print()
    print("=" * 80)
    print("최종 실험 결과")
    print("=" * 80)

    print(
        f"{'Hidden':<10}"
        f"{'Parameters':<15}"
        f"{'Final Loss':<15}"
        f"{'Test Acc (%)':<15}"
        f"{'Train Time (s)':<15}"
    )

    print("-" * 80)

    for result in results:
        print(
            f"{result['hidden_size']:<10}"
            f"{result['parameters']:<15,}"
            f"{result['final_loss']:<15.4f}"
            f"{result['accuracy'] * 100:<15.2f}"
            f"{result['training_seconds']:<15.2f}"
        )

    # =====================================================
    # 13. Parameter 증가 확인
    # =====================================================

    print()
    print("=" * 70)
    print("Hidden Size에 따른 Parameter 변화")
    print("=" * 70)

    for result in results:
        print(
            f"Hidden={result['hidden_size']:<4} "
            f"→ Parameters={result['parameters']:,}"
        )

    # =====================================================
    # 14. 가장 높은 Test Accuracy 확인
    # =====================================================

    best_result = max(
        results,
        key=lambda result: result["accuracy"]
    )

    print()
    print("=" * 70)
    print("이번 실험에서 가장 높은 Test Accuracy")
    print("=" * 70)

    print(f"Hidden Size : {best_result['hidden_size']}")
    print(f"Parameters  : {best_result['parameters']:,}")
    print(f"Final Loss  : {best_result['final_loss']:.4f}")
    print(f"Accuracy    : {best_result['accuracy'] * 100:.2f}%")
    print(f"Train Time  : {best_result['training_seconds']:.2f}초")

    print()
    print(
        "Hidden Size 변경 → Parameter 수 변화 "
        "→ GPU 학습 → Loss / Accuracy 비교"
    )


if __name__ == "__main__":
    main()