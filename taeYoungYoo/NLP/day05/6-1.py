# Mini 실습 ① — Dataset에서 Sample 꺼내기

from torch.utils.data import Dataset


# 1. 데이터 준비
sequences = [
    [2, 5, 8],
    [3, 7, 8, 9, 6],
    [4, 10],
    [1, 3, 5, 6]
]

labels = [1, 0, 1, 1]

# 2. Custom Dataset 정의
class TextDataset(Dataset):
    def __init__(self, sequences, labels):
        self.sequences = sequences
        self.labels = labels
    
    def __len__(self):
        return len(self.sequences)

    def __getitem__(self, idx):
        sequence = self.sequences[idx]
        label = self.labels[idx]

        return sequence, label

# 3. Dataset 생성
dataset = TextDataset(sequences, labels)

# 4. Dataset 크기 확인
print("Dataset Size:", len(dataset))


# 5. 첫 번째 Sample 확인
seq, label = dataset[0]

print("\n--- First Sample ---")
print("Sequence:", seq)
print("Label:", label)
print("Sequence Length:", len(seq))
print("type(seq):", type(seq))
print("type(label):", type(label))


# 6. 모든 Sample 확인
print("\n--- All Samples ---")

for i in range(len(dataset)):
    seq, label = dataset[i]

    print(
        f"index={i}, "
        f"sequence={seq}, "
        f"length={len(seq)}, "
        f"label={label}"
    )