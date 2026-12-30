# Mini 실습 ① — Classification Model 불러오기

from transformers import AutoTokenizer
from transformers import AutoModelForSequenceClassification

# 1. Model Name
model_name = "bert-base-multilingual-cased"

# 2. Tokenizer
tokenizer = AutoTokenizer.from_pretrained(model_name)

# 3. Class 수
num_labels = 3

# 4. Classification Model
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=num_labels
)

# 5. Label Mapping
id2label = {
    0: "부정",
    1: "중립",
    2: "긍정"
}

# 6. Prediction Mode
model.eval()

# 7. 확인
print("Model Name :", model_name)
print("num_labels :", model.config.num_labels)
print("Label      :", id2label)

print("\nClassification Model 준비 완료!")