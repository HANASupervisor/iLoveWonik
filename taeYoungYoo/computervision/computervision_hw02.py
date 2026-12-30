import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score


# ============================================================
# 0. 설정 및 환경 확인
# ============================================================

RANDOM_STATE = 42
TEST_SIZE = 0.2

IMAGE_SIZE = (64, 64)
BLUR_SIZE = (3, 3)
THRESHOLD = 80

# 이전 과제와 동일한 HOG 설정
hog = cv2.HOGDescriptor(
    _winSize=IMAGE_SIZE,
    _blockSize=(16, 16),
    _blockStride=(8, 8),
    _cellSize=(8, 8),
    _nbins=9,
)

# ============================================================
# 1. 데이터 불러오기
# ============================================================

digits = load_digits()

images = digits.images
y = digits.target

# load_digits의 픽셀값은 0~16이므로 0~255로 변환
images_uint8 = np.round(
    images / 16.0 * 255
).astype(np.uint8)

# 모든 이미지를 동일한 보간법으로 64×64로 확대
resized_images = np.stack([
    cv2.resize(
        img,
        IMAGE_SIZE,
        interpolation=cv2.INTER_LINEAR,
    )
    for img in images_uint8
])

print("원본 이미지 크기:", images.shape)
print("확대 이미지 크기:", resized_images.shape)

# 미션 1~3에서 같은 숫자 이미지를 사용
# 다른 이미지를 확인하려면 sample_idx를 변경
sample_idx = int(np.flatnonzero(y == 8)[0])
sample_img = resized_images[sample_idx]

print("비교할 이미지 인덱스:", sample_idx)
print("비교할 이미지 정답:", y[sample_idx])


# ============================================================
# 공통 함수
# ============================================================

def show_comparison(image_list, titles, figure_title):
    """여러 이미지를 한 줄로 비교하는 그래프를 생성한다."""
    fig, axes = plt.subplots(
        1,
        len(image_list),
        figsize=(3.5 * len(image_list), 3.5),
        squeeze=False,
    )

    for ax, img, title in zip(
        axes.ravel(),
        image_list,
        titles,
    ):
        ax.imshow(
            img,
            cmap="gray",
            vmin=0,
            vmax=255,
            interpolation="nearest",
        )
        ax.set_title(title)
        ax.axis("off")

    fig.suptitle(figure_title)
    fig.tight_layout()


def binarize(img, threshold=80):
    """指定した 임계값을 초과한 픽셀은 255, 나머지는 0으로 바꾼다."""
    _, binary = cv2.threshold(
        img,
        threshold,
        255,
        cv2.THRESH_BINARY,
    )
    return binary


def extract_hog(image_array):
    """각 이미지의 HOG 특징을 추출하여 2차원 배열로 반환한다."""
    return np.stack([
        hog.compute(img).ravel()
        for img in image_array
    ]).astype(np.float32)


# ============================================================
# 미션 1. Gaussian Blur 강도 비교
# ============================================================

blur_sizes = [(3, 3), (5, 5), (7, 7)]

blur_examples = [
    cv2.GaussianBlur(sample_img, kernel, 0)
    for kernel in blur_sizes
]

show_comparison(
    [sample_img] + blur_examples,
    ["Before Blur", "Blur 3x3", "Blur 5x5", "Blur 7x7"],
    "Mission 1: Gaussian Blur Comparison",
)

print("\n[미션 1 분석 참고]")
print(
    "커널이 커질수록 밝기 변화가 완만해져 숫자의 경계가 흐려지고, "
    "가는 획이나 작은 내부 공간이 덜 뚜렷해질 수 있습니다."
)
print(
    "일반적으로 (3, 3)이 원본을 적게 변화시키지만, "
    "어느 크기가 형태를 가장 잘 유지하는지는 출력 이미지를 확인하세요."
)


# ============================================================
# 미션 2. Blur 적용 전후 Threshold 비교
# ============================================================

# 방법 A: Resize → Threshold
sample_binary_a = binarize(sample_img, THRESHOLD)

# 방법 B: Resize → Gaussian Blur → Threshold
sample_blurred = cv2.GaussianBlur(
    sample_img,
    BLUR_SIZE,
    0,
)
sample_binary_b = binarize(sample_blurred, THRESHOLD)

show_comparison(
    [sample_img, sample_binary_a, sample_binary_b],
    [
        "Resized Grayscale",
        "A: Threshold 80",
        "B: Blur 3x3 + Threshold 80",
    ],
    "Mission 2: Threshold With / Without Blur",
)

# 두 이진화 결과가 실제로 얼마나 다른지 확인
changed_pixels = int(np.count_nonzero(
    sample_binary_a != sample_binary_b
))
changed_ratio = changed_pixels / sample_binary_a.size * 100

print("\n[미션 2 결과]")
print(f"서로 달라진 픽셀: {changed_pixels}개")
print(f"전체 픽셀 중 차이 비율: {changed_ratio:.2f}%")

print("\n[미션 2 분석 참고]")
print(
    "Blur는 주변 밝기를 섞기 때문에 임계값 부근의 픽셀이 "
    "다르게 이진화될 수 있습니다."
)
print(
    "경계의 작은 요철이 줄어들 수도 있지만, 가는 획이나 "
    "좁은 공간도 변할 수 있어 항상 더 좋은 것은 아닙니다."
)


# ============================================================
# 미션 3. Threshold 50 / 100 / 150 비교
# ============================================================

threshold_values = [50, 100, 150]

# Threshold 효과만 비교하도록 Blur 조건은 (3, 3)으로 고정
threshold_examples = [
    binarize(sample_blurred, value)
    for value in threshold_values
]

show_comparison(
    threshold_examples,
    [f"Threshold = {value}" for value in threshold_values],
    "Mission 3: Threshold Comparison (Blur 3x3 Fixed)",
)

print("\n[미션 3 결과]")

for value, binary in zip(
    threshold_values,
    threshold_examples,
):
    white_pixels = int(np.count_nonzero(binary))
    print(
        f"Threshold {value}: "
        f"숫자 영역의 흰색 픽셀 {white_pixels}개"
    )

print("\n[미션 3 분석 참고]")
print(
    "검은 배경에 흰 숫자이므로 임계값이 높아질수록 "
    "흰색 숫자 영역이 줄어들거나 유지됩니다."
)
print(
    "낮은 값에서는 획이 두꺼워지고, 높은 값에서는 "
    "약한 획이 사라지거나 끊길 수 있습니다."
)
print(
    "숫자의 획과 내부 공간이 가장 잘 보존되는 값을 "
    "이미지를 보고 선택하세요."
)


# ============================================================
# 미션 4. 전체 데이터 전처리 및 HOG 추출
# ============================================================

# 방법 A: Blur 없이 Threshold
binary_images_a = np.stack([
    binarize(img, THRESHOLD)
    for img in resized_images
])

# 방법 B: (3, 3) Blur 후 Threshold
binary_images_b = np.stack([
    binarize(
        cv2.GaussianBlur(img, BLUR_SIZE, 0),
        THRESHOLD,
    )
    for img in resized_images
])

print("\nHOG 특징 추출 중...")

X_a = extract_hog(binary_images_a)
X_b = extract_hog(binary_images_b)

print("방법 A HOG 크기:", X_a.shape)
print("방법 B HOG 크기:", X_b.shape)

assert X_a.shape == X_b.shape
assert X_a.shape[1] == hog.getDescriptorSize()

# 중요: 인덱스를 한 번만 분할하여 두 방법에 동일하게 사용
train_idx, test_idx = train_test_split(
    np.arange(len(y)),
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y,
)

y_train = y[train_idx]
y_test = y[test_idx]

print("학습 이미지 수:", len(train_idx))
print("테스트 이미지 수:", len(test_idx))

features = {
    "A": X_a,
    "B": X_b,
}

method_names = {
    "A": "Threshold only",
    "B": "Blur + Threshold",
}

# 방법별 학습 모델과 예측 결과를 따로 보관
models = {}
predictions = {}
accuracies = {}
result_rows = []

for method, X in features.items():
    print(f"\n방법 {method} 학습 중...")

    model = SVC(
        kernel="rbf",
        C=10,
        gamma="scale",
    )

    model.fit(X[train_idx], y_train)
    pred = model.predict(X[test_idx])

    accuracy = accuracy_score(y_test, pred)
    correct = int(np.count_nonzero(y_test == pred))

    models[method] = model
    predictions[method] = pred
    accuracies[method] = accuracy

    result_rows.append({
        "Method": method_names[method],
        "Accuracy (%)": accuracy * 100,
        "Correct": correct,
        "Wrong": len(y_test) - correct,
    })

result_df = pd.DataFrame(result_rows)

print("\n[미션 4 정확도 비교]")
print(
    result_df.to_string(
        index=False,
        float_format=lambda value: f"{value:.2f}",
    )
)

# 최고 정확도 동률 처리
if accuracies["A"] == accuracies["B"]:
    best_method = "A"
    print("\n두 방법의 정확도가 같습니다.")
    print("미션 5에서는 동률 처리 기준으로 방법 A를 사용합니다.")
else:
    best_method = max(accuracies, key=accuracies.get)
    print(
        f"\n더 높은 정확도를 보인 방법: "
        f"{best_method} ({method_names[best_method]})"
    )

difference_pp = (
    accuracies["B"] - accuracies["A"]
) * 100

print(f"방법 B - 방법 A 정확도 차이: {difference_pp:+.2f}%p")

# 같은 테스트 이미지에서 예측이 어떻게 바뀌었는지 확인
a_correct = predictions["A"] == y_test
b_correct = predictions["B"] == y_test

fixed_by_blur = int(np.count_nonzero(
    (~a_correct) & b_correct
))
worsened_by_blur = int(np.count_nonzero(
    a_correct & (~b_correct)
))

print(f"A 오답 → B 정답: {fixed_by_blur}장")
print(f"A 정답 → B 오답: {worsened_by_blur}장")

print("\n[미션 4 분석 참고]")

if difference_pp > 0:
    print(
        "이번 실험에서는 Blur를 추가했을 때 정확도가 높았습니다. "
        "작은 경계 변화가 완화되어 분류에 유리한 특징이 "
        "추출되었을 가능성이 있습니다."
    )
elif difference_pp < 0:
    print(
        "이번 실험에서는 Blur 없이 처리했을 때 정확도가 높았습니다. "
        "Blur가 숫자를 구분하는 세부 획이나 공간을 변화시켰을 "
        "가능성이 있습니다."
    )
else:
    print(
        "이번 실험에서는 두 방법의 정확도가 같았습니다. "
        "다만 전체 정답 수가 같아도 틀린 이미지가 같다는 뜻은 아닙니다."
    )

print(
    "위 원인은 해석 가설입니다. 한 장의 시각적 선명도와 "
    "전체 테스트 정확도가 반드시 일치하지는 않습니다."
)

# 정확도 비교 그래프
fig, ax = plt.subplots(figsize=(8, 5))

bars = ax.bar(
    result_df["Method"],
    result_df["Accuracy (%)"],
    color=["#8AB6D6", "#A8D5BA"],
)

ax.bar_label(bars, fmt="%.2f%%", padding=4)
ax.set_ylim(0, 105)
ax.set_ylabel("Accuracy (%)")
ax.set_title("Mission 4: SVM Accuracy Comparison")
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)

fig.tight_layout()


# ============================================================
# 미션 5. 더 좋은 방법의 오분류 이미지 분석
# ============================================================

y_pred = predictions[best_method]
wrong_idx = np.where(y_test != y_pred)[0]

best_binary_images = (
    binary_images_a
    if best_method == "A"
    else binary_images_b
)

print("\n[미션 5 결과]")
print("선택한 전처리:", method_names[best_method])
print("오분류 이미지 수:", len(wrong_idx))

if len(wrong_idx) == 0:
    print("이번 테스트에서는 오분류가 없어 분석할 이미지가 없습니다.")

else:
    # 자주 혼동한 숫자 조합을 집계
    confusion_pairs = pd.DataFrame({
        "True": y_test[wrong_idx],
        "Predicted": y_pred[wrong_idx],
    })

    pair_counts = (
        confusion_pairs
        .groupby(["True", "Predicted"])
        .size()
        .reset_index(name="Count")
        .sort_values("Count", ascending=False)
    )

    print("\n오분류 유형별 개수:")
    print(pair_counts.to_string(index=False))

    # 가능한 한 서로 다른 오분류 유형부터 선택
    selected_positions = []
    seen_pairs = set()
    n_show = min(6, len(wrong_idx))

    for position in wrong_idx:
        pair = (
            int(y_test[position]),
            int(y_pred[position]),
        )

        if pair not in seen_pairs:
            selected_positions.append(int(position))
            seen_pairs.add(pair)

        if len(selected_positions) == n_show:
            break

    # 유형이 적으면 나머지 오분류 이미지로 채우기
    if len(selected_positions) < n_show:
        for position in wrong_idx:
            if int(position) not in selected_positions:
                selected_positions.append(int(position))

            if len(selected_positions) == n_show:
                break

    # 한 행마다 원본과 실제 HOG 입력 이미지를 나란히 표시
    fig, axes = plt.subplots(
        n_show,
        2,
        figsize=(7, 2.5 * n_show),
        squeeze=False,
    )

    analysis_rows = []

    for row, position in enumerate(selected_positions):
        original_idx = int(test_idx[position])
        true_label = int(y_test[position])
        predicted_label = int(y_pred[position])

        axes[row, 0].imshow(
            images_uint8[original_idx],
            cmap="gray",
            vmin=0,
            vmax=255,
            interpolation="nearest",
        )
        axes[row, 0].set_title(
            f"#{row + 1} Original | T:{true_label} / P:{predicted_label}"
        )

        axes[row, 1].imshow(
            best_binary_images[original_idx],
            cmap="gray",
            vmin=0,
            vmax=255,
            interpolation="nearest",
        )
        axes[row, 1].set_title(
            f"#{row + 1} HOG Input | T:{true_label} / P:{predicted_label}"
        )

        for ax in axes[row]:
            ax.axis("off")

        # 실제 관찰 없이 오분류 원인을 단정하지 않도록
        # 세부 형태 설명은 출력 이미지를 보고 작성
        analysis_rows.append({
            "번호": row + 1,
            "원본 인덱스": original_idx,
            "실제 숫자": true_label,
            "예측 숫자": predicted_label,
            "서로 비슷해 보이는 부분": "이미지를 보고 작성",
        })

    fig.suptitle(
        f"Mission 5: Errors / Method {best_method}",
        fontsize=13,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.97))

    print("\n[미션 5 제출용 분석표]")
    print(pd.DataFrame(analysis_rows).to_string(index=False))

    if len(wrong_idx) < 3:
        print(
            "\n오분류 이미지가 3장 미만입니다. "
            "존재하지 않는 오분류를 추가하지 말고 실제 개수를 기록하세요."
        )

    print("\n[미션 5 관찰 기준]")
    print("1. 닫힌 고리나 내부 빈 공간의 개수와 위치")
    print("2. 세로획과 가로획의 연결 또는 끊김")
    print("3. 위쪽과 아래쪽 곡선의 형태")
    print("4. 숫자의 기울기와 획의 두께")
    print("5. 전처리 후 사라지거나 새로 연결된 부분")


# ============================================================
# 그래프 표시
# ============================================================

print("\n모든 계산이 끝났습니다. 그래프를 표시합니다.")
print("모든 그래프 창을 닫으면 프로그램이 종료됩니다.")

plt.show()