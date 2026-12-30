# Mini 실습 ② — DataLoader Batch 확인

import torch

from torch.utils.data import Dataset, DataLoader
from torch.nn.utils.rnn import pad_sequence


# --------------------------------
# 1. 데이터 준비
# --------------------------------

sequences = [
    [2, 5, 8],
    [3, 7, 8, 9, 6],
    [4, 10],
    [1, 3, 5, 6]
]

labels = [1, 0, 1, 1]


# --------------------------------
# 2. Custom Dataset
# --------------------------------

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


# --------------------------------
# 3. Dataset 생성
# --------------------------------

dataset = TextDataset(sequences, labels)


# --------------------------------
# 4. collate_fn
# --------------------------------

def collate_fn(batch):

    # Sequence와 Label 분리
    sequences, labels = zip(*batch)

    # 각 Sequence를 Tensor로 변환
    sequences = [
        torch.tensor(seq)
        for seq in sequences
    ]

    # Padding
    padded_sequences = pad_sequence(
        sequences,
        batch_first=True,
        padding_value=0
    )

    # Label Tensor
    labels = torch.tensor(labels)

    return padded_sequences, labels


# --------------------------------
# 5. DataLoader
# --------------------------------

dataloader = DataLoader(
    dataset,
    batch_size=4,
    shuffle=False,
    collate_fn=collate_fn
)


# --------------------------------
# 6. 첫 번째 Batch 확인
# --------------------------------

for input_ids, labels in dataloader:

    print("input_ids:")
    print(input_ids)

    print("\nlabels:")
    print(labels)

    print("\ninput_ids shape:", input_ids.shape)
    print("labels shape:", labels.shape)

    break