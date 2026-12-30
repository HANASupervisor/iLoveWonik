from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


# ============================================================
# 1. 기본 설정
# ============================================================

# 현재 Python 파일이 있는 폴더
BASE_DIR = Path(__file__).resolve().parent

# 같은 폴더의 reviews.csv 경로
DATA_PATH = BASE_DIR / "reviews.csv"

# 사용할 Column 이름
TEXT_COL = "text"
LABEL_COL = "label"

# Label ID 의미
label_map = {
    0: "부정",
    1: "긍정",
}


# ============================================================
# 2. Dataset 불러오기
# ============================================================

df = pd.read_csv(DATA_PATH)

print(df.head())
print("Dataset Shape:", df.shape)


# ============================================================
# 3. 필수 Column 확인
# ============================================================

required_columns = {TEXT_COL, LABEL_COL}
missing_columns = required_columns - set(df.columns)

if missing_columns:
    raise ValueError(
        f"필수 Column이 없습니다: {sorted(missing_columns)}"
    )


# ============================================================
# 4. 결측치 / Label 값 확인
# ============================================================

print("결측치:")
print(df[[TEXT_COL, LABEL_COL]].isnull().sum())

print("Label 분포:")
print(
    df[LABEL_COL]
    .value_counts()
    .sort_index()
)

# Dataset에 0, 1 이외의 Label이 있는지 검사
unexpected_labels = (
    set(df[LABEL_COL].dropna().unique())
    - set(label_map.keys())
)

if unexpected_labels:
    raise ValueError(
        f"예상하지 못한 Label: {unexpected_labels}"
    )


# ============================================================
# 5. Train / Validation 분리
# ============================================================

train_df, val_df = train_test_split(
    df,

    # 전체 Dataset의 20%를 Validation으로 사용
    test_size=0.2,

    # 실행할 때마다 같은 방식으로 분할되도록 랜덤값 고정
    random_state=42,

    # 긍정 / 부정 비율을 유지하면서 분할
    stratify=df[LABEL_COL],
)

# index를 다시 0부터 정리
train_df = train_df.reset_index(drop=True)
val_df = val_df.reset_index(drop=True)


# ============================================================
# 6. 결과 확인
# ============================================================

print("전체 Dataset      :", len(df))
print("Train Dataset     :", len(train_df))
print("Validation Dataset:", len(val_df))

print("\nTrain Label 분포:")
print(train_df[LABEL_COL].value_counts().sort_index())

print("\nValidation Label 분포:")
print(val_df[LABEL_COL].value_counts().sort_index())


# ============================================================
# 7. Sample 확인
# ============================================================

sample = train_df.iloc[0]

text = sample[TEXT_COL]
label = int(sample[LABEL_COL])

print("\nSample Text :", text)
print("Label ID    :", label)
print("Label       :", label_map[label])