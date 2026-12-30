import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification


# 1. Model 설정
model_name = "bert-base-multilingual-cased"
num_labels = 3

id2label = {
    0: "부정",
    1: "중립",
    2: "긍정"
}


# 2. Tokenizer / Model 준비
tokenizer = AutoTokenizer.from_pretrained(model_name)

model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=num_labels
)

model.eval()


# 3. 입력 문장
text = "영화가 정말 재미있어요."


# 4. Tokenizer
inputs = tokenizer(
    text,
    return_tensors="pt",
    padding=True,
    truncation=True,
    max_length=128
)

print("Input Shape :", inputs["input_ids"].shape)


# 5. Model Forward
with torch.no_grad():
    outputs = model(**inputs)


# 6. Logits
logits = outputs.logits

print("Logits :", logits)
print("Logits Shape :", logits.shape)


# 7. Class별 Logit
for class_id in range(num_labels):
    score = logits[0, class_id].item()

    print(
        f"{id2label[class_id]} : {score:.4f}"
    )


# 8. 가장 큰 Logit의 Class 선택
pred = logits.argmax(dim=-1)

print("argmax 결과 :", pred)


# 9. Tensor → Integer
pred_id = pred.item()


# 10. Class ID → Label
predicted_label = id2label[pred_id]


# 11. 최종 결과
print("Predicted Class ID :", pred_id)
print("Prediction :", predicted_label)