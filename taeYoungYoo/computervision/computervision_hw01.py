import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)


# 0. 데이터 불러오기 및 기본 설정
RANDOM_STATE = 42
TEST_SIZE = 0.2
TRAIN_THRESHOLD = 80

# 별도 파일 다운로드 없이 손글씨 숫자 데이터 불러오기
digits = load_digits()

# images: 8 * 8 원본 이미지
# y: 각 이미지의 정답 숫자(0 ~ 9)
images = digits.images
y = digits.target

print('원본 이미지 데이터 크기:', images.shape)
print('정답 데이터 크기:', y.shape)
print('원본 픽셀값 범위:', images.min(), '~', images.max())

# 중요: load_digits의 픽셀 값은 0 ~ 16
# Threshold 40, 80, 120을 적용하려면 0~255 범위로 변환해야함.
images_uint8 = np.round(images / 16.0 * 255).astype(np.uint8)

# 과제의 HOG 입력 크기에 맞춰 8*8 -> 64*64 확대
# 확대는 새로운 정보를 만드는 것이 아니라 입력 크기를 맞추는 과정
resized_images = np.stack([
    cv2.resize(img, (64, 64), interpolation=cv2.INTER_LINEAR,)
    for img in images_uint8
])

print('크기 변환 후:', resized_images.shape)


# 미션 1. Threshold 값에 따른 이미지 변화 확인

# 숫자 8 이미지 중 첫번째를 선택
# 다른 이미지를 보고 싶으면 sample_idx를 변경
sample_idx = np.flatnonzero(y == 8)[0]
sample_img = resized_images[sample_idx]

threshold_values = [40, 80, 120]

# 원본과 Threshold 결과 3개를 한 화면에 표시
fig, axes = plt.subplots(1, 4, figsize=(13, 3.5))

axes[0].imshow(
    sample_img,
    cmap='gray',
    vmin=0,
    vmax=255,
)
axes[0].set_title(f"Grayscale / label: {y[sample_idx]}")
axes[0].axis('off')

for ax, threshold in zip(axes[1:], threshold_values):
    # 임계값 초과 픽셀은 255, 나머지는 0으로 변환
    _, binary_img = cv2.threshold(
        sample_img,
        threshold,
        255,
        cv2.THRESH_BINARY,
    )

    ax.imshow(
        binary_img,
        cmap="gray",
        vmin=0,
        vmax=255,
    )
    ax.set_title(f"Threshold = {threshold}")
    ax.axis("off")

plt.suptitle("Mission 1: Threshold Comparison")
plt.tight_layout()
plt.show()

print("\n[미션 1 분석 참고]")
print("Threshold가 낮으면 더 많은 픽셀이 흰색이 되어 획이 두꺼워집니다.")
print("Threshold가 높으면 밝은 픽셀만 남아 획이 가늘어지거나 끊길 수 있습니다.")
print("출력 이미지를 보고 획과 내부 빈 공간이 가장 잘 유지되는 값을 선택하세요.")


# ============================================================
# 미션 2. 전체 이미지 전처리 및 HOG 특징 추출
# ============================================================

# 모든 이미지에 같은 Threshold 80 적용
binary_images = np.stack([
    cv2.threshold(
        img,
        TRAIN_THRESHOLD,
        255,
        cv2.THRESH_BINARY,
    )[1]
    for img in resized_images
])

# 과제에서 제시한 HOG 설정
hog = cv2.HOGDescriptor(
    _winSize=(64, 64),
    _blockSize=(16, 16),
    _blockStride=(8, 8),
    _cellSize=(8, 8),
    _nbins=9,
)

# 각 이미지의 HOG 특징을 1차원 벡터로 변환하여 저장
X = np.stack([
    hog.compute(img).ravel()
    for img in binary_images
]).astype(np.float32)

print("\n[미션 2 결과]")
print("X.shape:", X.shape)
print("전체 이미지 개수:", X.shape[0])
print("이미지 한 장의 HOG 특징 개수:", X.shape[1])

# HOG 특징 개수 검증
assert X.shape == (len(images), hog.getDescriptorSize())

print("\n[미션 2 분석]")
print("HOG는 픽셀 밝기 자체보다 밝기가 변하는 방향과 크기를 이용합니다.")
print("이를 통해 숫자의 획과 윤곽선 같은 형태 정보를 특징으로 표현합니다.")
print("다만 HOG가 원본 픽셀보다 항상 높은 정확도를 보장하는 것은 아닙니다.")


# ============================================================
# 미션 3. 데이터 분할 및 SVM 학습
# ============================================================

# 이미지 인덱스를 분할하면 오분류 결과와 원본 이미지를
# 나중에 정확하게 연결할 수 있음
all_indices = np.arange(len(y))

train_idx, test_idx = train_test_split(
    all_indices,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y,  # 학습·테스트의 숫자별 비율 유지
)

X_train = X[train_idx]
X_test = X[test_idx]

y_train = y[train_idx]
y_test = y[test_idx]

print("\n[데이터 분할]")
print("학습 데이터:", X_train.shape)
print("테스트 데이터:", X_test.shape)

# 과제에서 지정한 SVM 모델
svm_model = SVC(
    kernel="rbf",
    C=10,
    gamma="scale",
)

svm_model.fit(X_train, y_train)

# 다른 모델의 예측값과 섞이지 않도록 별도 이름으로 보관
svm_pred = svm_model.predict(X_test)

svm_accuracy = accuracy_score(y_test, svm_pred)
svm_correct = np.count_nonzero(y_test == svm_pred)

print("\n[미션 3 결과]")
print(f"SVM 정확도: {svm_accuracy:.4f}")
print(f"SVM 정확도(%): {svm_accuracy * 100:.2f}%")

print("\n[미션 3 분석]")
print(
    f"테스트 이미지 {len(y_test)}장 중 {svm_correct}장을 맞혔으며, "
    f"약 {svm_accuracy * 100:.2f}%의 숫자를 정확하게 분류했습니다."
)


# ============================================================
# 미션 4. SVM / KNN / Random Forest 비교
# ============================================================

# 모든 모델에 동일한 학습 데이터와 테스트 데이터를 사용
models = {
    "SVM": svm_model,
    "KNN": KNeighborsClassifier(n_neighbors=3),
    "RandomForest": RandomForestClassifier(
        n_estimators=200,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    ),
}

results = []

for model_name, model in models.items():
    if model_name == "SVM":
        # 미션 3에서 이미 학습한 SVM 결과 재사용
        pred = svm_pred
    else:
        model.fit(X_train, y_train)
        pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, pred)

    results.append({
        "Model": model_name,
        "Accuracy": accuracy,
        "Accuracy (%)": accuracy * 100,
        "Correct": np.count_nonzero(y_test == pred),
        "Wrong": np.count_nonzero(y_test != pred),
    })

    print(f"{model_name} 정확도: {accuracy * 100:.2f}%")

result_df = pd.DataFrame(results)

print("\n[미션 4 모델 비교표]")
print(
    result_df.to_string(index=False,
        formatters={
            "Accuracy": "{:.4f}".format,
            "Accuracy (%)": "{:.2f}".format,
        },
    )
)

# 정확도 비교 그래프
fig, ax = plt.subplots(figsize=(8, 5))

bars = ax.bar(
    result_df["Model"],
    result_df["Accuracy (%)"],
    color=["#8AB6D6", "#A8D5BA", "#F4BF96"],
)

ax.bar_label(bars, fmt="%.2f%%", padding=4)
ax.set_ylim(0, 105)
ax.set_ylabel("Accuracy (%)")
ax.set_title("Mission 4: Model Accuracy Comparison")
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)

plt.tight_layout()
plt.show()

# 동률일 경우 최고 정확도 모델을 모두 출력
best_accuracy = result_df["Accuracy"].max()
best_models = result_df.loc[
    result_df["Accuracy"] == best_accuracy,
    "Model",
].tolist()

print("\n[미션 4 분석]")
print(
    f"이번 테스트에서 가장 높은 정확도를 보인 모델은 "
    f"{', '.join(best_models)}이며, 정확도는 "
    f"{best_accuracy * 100:.2f}%입니다."
)
print("이 결과는 현재 전처리, 데이터 분할 및 모델 설정을 기준으로 한 비교입니다.")


# ============================================================
# 미션 5-1. SVM 혼동행렬
# ============================================================

# 반드시 SVM 예측값으로 혼동행렬 계산
cm = confusion_matrix(
    y_test,
    svm_pred,
    labels=np.arange(10),
)

fig, ax = plt.subplots(figsize=(9, 8))

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=np.arange(10),
)

disp.plot(
    ax=ax,
    cmap="Blues",
    values_format="d",
    colorbar=False,
)

ax.set_title("Mission 5: SVM Confusion Matrix")
ax.set_xlabel("Predicted Label")
ax.set_ylabel("True Label")

plt.tight_layout()
plt.show()

print("\n[혼동행렬 읽는 방법]")
print("행: 실제 정답 / 열: 예측값")
print("대각선: 올바르게 분류한 이미지 개수")
print("대각선 밖: 잘못 분류한 이미지 개수")


# ============================================================
# 미션 5-2. 어떤 숫자를 혼동했는지 출력
# ============================================================

confused_pairs = []

for true_label in range(10):
    for predicted_label in range(10):
        count = int(cm[true_label, predicted_label])

        if true_label != predicted_label and count > 0:
            confused_pairs.append({
                "True": true_label,
                "Predicted": predicted_label,
                "Count": count,
            })

# 오분류가 많은 순으로 정렬
confused_pairs.sort(
    key=lambda item: (-item["Count"], item["True"], item["Predicted"])
)

print("\n[미션 5 오분류 유형]")

if confused_pairs:
    print(pd.DataFrame(confused_pairs))

    for item in confused_pairs:
        print(
            f"실제 {item['True']} → 예측 {item['Predicted']}: "
            f"{item['Count']}장"
        )
else:
    print("오분류된 이미지가 없습니다.")


# ============================================================
# 미션 5-3. 오분류 이미지 출력
# ============================================================

# 테스트 데이터 내부에서 오분류된 위치
wrong_idx = np.flatnonzero(y_test != svm_pred)

print(f"\n전체 테스트 이미지 수: {len(y_test)}장")
print(f"SVM 오분류 이미지 수: {len(wrong_idx)}장")

if len(wrong_idx) > 0:
    # 최대 12장의 오분류 이미지 표시
    n_show = min(12, len(wrong_idx))
    n_cols = min(4, n_show)
    n_rows = (n_show + n_cols - 1) // n_cols

    fig, axes = plt.subplots(
        n_rows,
        n_cols,
        figsize=(3 * n_cols, 3 * n_rows),
        squeeze=False,
    )

    for ax in axes.ravel():
        ax.axis("off")

    for ax, test_position in zip(
        axes.ravel(),
        wrong_idx[:n_show],
    ):
        # 테스트 데이터 위치를 전체 데이터의 원본 인덱스로 변환
        original_idx = test_idx[test_position]

        ax.imshow(
            images_uint8[original_idx],
            cmap="gray",
            vmin=0,
            vmax=255,
            interpolation="nearest",
        )

        ax.set_title(
            f"T: {y_test[test_position]} / "
            f"P: {svm_pred[test_position]}",
            color="darkred",
        )

    plt.suptitle("SVM Misclassified Images (T: True / P: Predicted)")
    plt.tight_layout()
    plt.show()

    print("\n[미션 5 분석]")
    print(
        f"SVM은 테스트 이미지 {len(y_test)}장 중 "
        f"{len(wrong_idx)}장을 잘못 분류했습니다."
    )

    # 가장 자주 발생한 혼동 유형을 동률 포함 출력
    max_count = confused_pairs[0]["Count"]

    most_confused = [
        f"실제 {item['True']} → 예측 {item['Predicted']}"
        for item in confused_pairs
        if item["Count"] == max_count
    ]

    print(
        "가장 자주 발생한 오분류는 "
        + ", ".join(most_confused)
        + f"이며, 각 {max_count}장입니다."
    )
    print(
        "표시된 이미지에서 획의 연결, 기울기, 내부 빈 공간 등을 확인하여 "
        "실제 숫자와 예측 숫자가 어떤 점에서 비슷한지 분석하세요."
    )

else:
    print("\n[미션 5 분석]")
    print("이번 테스트에서는 모든 이미지를 정확하게 분류했습니다.")