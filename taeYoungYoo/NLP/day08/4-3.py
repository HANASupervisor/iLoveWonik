# Mini 실습 확장 ② — Token까지 같이 보자

from transformers import AutoTokenizer

# 1. Tokenizer 준비
tokenizer = AutoTokenizer.from_pretrained(
    "bert-base-uncased"
)

# 2. 문장 준비
text = (
    "BERT is a powerful pretrained language model "
    "that can understand the context of a sentence."
)

# 3. 원래 Token 확인
original_tokens = tokenizer.tokenize(text)

print("Original Tokens:")
print(original_tokens)
print("Token Count:", len(original_tokens))


# 4. max_length 변경하며 비교
max_lengths = [8, 12, 20]

for max_len in max_lengths:

    encoded = tokenizer(
        text,
        padding="max_length",
        truncation=True,
        max_length=max_len,
        return_tensors="pt"
    )

    # Tensor 가져오기
    ids = encoded["input_ids"][0]
    mask = encoded["attention_mask"][0]

    # ID → Token
    tokens = tokenizer.convert_ids_to_tokens(ids)

    print("\n" + "=" * 65)
    print("max_length =", max_len)
    print("Shape =", encoded["input_ids"].shape)
    print("=" * 65)

    print(
        f"{'Pos':>3} | "
        f"{'Token':12s} | "
        f"{'Token ID':>8} | "
        f"{'Mask':>4}"
    )

    print("-" * 45)

    for i, (token, token_id, m) in enumerate(
        zip(tokens, ids, mask)
    ):
        print(
            f"{i:3d} | "
            f"{token:12s} | "
            f"{token_id.item():8d} | "
            f"{m.item():4d}"
        )

    # 실제 Token / Padding 개수
    real_count = mask.sum().item()
    pad_count = (mask == 0).sum().item()

    print("\n실제 Token 위치 수:", real_count)
    print("Padding 위치 수:", pad_count)