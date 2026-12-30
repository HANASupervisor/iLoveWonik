from torchvision import datasets, transforms
import matplotlib.pyplot as plt


# 1. Transform
transform = transforms.ToTensor()


# 2. FashionMNIST Dataset
train_dataset = datasets.FashionMNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)


# 3. Class Name
class_names = [
    "T-shirt/top",
    "Trouser",
    "Pullover",
    "Dress",
    "Coat",
    "Sandal",
    "Shirt",
    "Sneaker",
    "Bag",
    "Ankle boot"
]


# 4. Dataset Size
print("Dataset size:", len(train_dataset))


# 5. 하나의 Sample
image, label = train_dataset[0]

print("Image shape:", image.shape)
print("Label:", label)
print("Class:", class_names[label])


# 6. 처음 10개 이미지 시각화
fig, axes = plt.subplots(
    2,
    5,
    figsize=(10, 4)
)

for i in range(10):

    image, label = train_dataset[i]

    row = i // 5
    col = i % 5

    axes[row, col].imshow(
        image.squeeze(),
        cmap="gray"
    )

    axes[row, col].set_title(
        f"{label}: {class_names[label]}"
    )

    axes[row, col].axis("off")


plt.tight_layout()
plt.show()