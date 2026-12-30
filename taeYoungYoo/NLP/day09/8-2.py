from pathlib import Path
import pandas as pd

from sklearn.model_selection import train_test_split
from transformers import AutoTokenizer


# ============================================================
# 1. 기본 설정
# ============================================================

# 현재 Python 파일이 있는 폴더
BASE_DIR = Path(__file__).resolve().parent

# 같은 폴더의 reviews.csv 사용
DATA_PATH = BASE_DIR / "reviews.csv"

# 사용할 사전학습 BERT
MODEL_NAME = "bert-base-multilingual-cased"

# 문장 하나를 최대 32개의 Token 자리로 처리
MAX_LENGTH = 32

# CSV Column 이름
TEXT_COL = "text"
LABEL_COL = "label"

# 숫자 Label 의미
label_map = {
    0: "부정",
    1: "긍정",
}


# ============================================================
# 2. Dataset 불러오기
# ============================================================

df = pd.read_csv(DATA_PATH)


# ============================================================
# 3. Train / Validation 분리
# ============================================================

train_df, val_df = train_test_split(
    df,

    # 전체 데이터의 20%를 Validation으로 사용
    test_size=0.2,

    # 매번 동일하게 데이터가 분리되도록 랜덤값 고정
    random_state=42,

    # 긍정 / 부정 비율을 유지하면서 분리
    stratify=df[LABEL_COL],
)


# ============================================================
# 4. BERT Tokenizer 불러오기
# ============================================================

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)


# ============================================================
# 5. Train Dataset에서 문장 하나 가져오기
# ============================================================

text = train_df.iloc[0][TEXT_COL]
label = int(train_df.iloc[0][LABEL_COL])

print("Text :", text)
print("Label:", label_map[label])


# ============================================================
# 6. 문장 → Token 확인
# ============================================================

tokens = tokenizer.tokenize(text)

print("Tokens:")
print(tokens)


# ============================================================
# 7. Token → Token ID 확인
# ============================================================

token_ids = tokenizer.convert_tokens_to_ids(tokens)

print("Token IDs:")
print(token_ids)


# ============================================================
# 8. Special Token 확인
# ============================================================

# [CLS] : 문장 시작 / 문장 대표 위치
# [SEP] : 문장 끝 또는 문장 구분
# [PAD] : 길이를 맞추기 위한 빈칸
# [UNK] : Tokenizer가 처리할 수 없는 Token

print("CLS:", tokenizer.cls_token)
print("SEP:", tokenizer.sep_token)
print("PAD:", tokenizer.pad_token)
print("UNK:", tokenizer.unk_token)


# ============================================================
# 9. 실제 Tokenizer 실행
# ============================================================

encoding = tokenizer(
    text,

    # PyTorch Tensor로 반환
    return_tensors="pt",

    # 문장이 짧으면 [PAD]를 넣어서 32칸으로 맞춤
    padding="max_length",

    # 문장이 32 Token보다 길면 뒤를 자름
    truncation=True,

    # 최종 Sequence 길이
    max_length=MAX_LENGTH,
)


# ============================================================
# 10. BERT 입력값 확인
# ============================================================

input_ids = encoding["input_ids"]
attention_mask = encoding["attention_mask"]

print("input_ids:")
print(input_ids)

print("attention_mask:")
print(attention_mask)

print("input_ids Shape:", input_ids.shape)
print("attention_mask Shape:", attention_mask.shape)


# ============================================================
# 11. Token ID → Token으로 다시 확인
# ============================================================

final_tokens = tokenizer.convert_ids_to_tokens(
    input_ids[0]
)

print("Final Tokens:")
print(final_tokens)


# ============================================================
# 12. 여러 문장을 Batch로 Tokenize
# ============================================================

texts = train_df[TEXT_COL].head(3).tolist()

batch_encoding = tokenizer(
    texts,

    # PyTorch Tensor 반환
    return_tensors="pt",

    # Batch에서 가장 긴 문장에 맞춰 Padding
    padding=True,

    # 32 Token보다 긴 문장은 자름
    truncation=True,

    max_length=MAX_LENGTH,
)

print("Batch input_ids Shape:")
print(batch_encoding["input_ids"].shape)

print("Batch attention_mask Shape:")
print(batch_encoding["attention_mask"].shape)