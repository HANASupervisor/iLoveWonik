import torchvision.models as models
import torch

# Step 1. Pretrained ResNet18 불러오기
model = models.resnet18(
    weights = models.ResNet18_Weights.DEFAULT
)

# Step 2. 전체 Model 구조 확인
print('==== ResNet18 Model ====')
print(model)

# 마지막 fc layer 확인
print('==== FC Layer ====')
print(model.fc)

# in_features 확인
print('==== in_features ====')
print(model.fc.in_features)

# out_features 확인
print('==== out_features ====')
print(model.fc.out_features)





















