# ============================================================
# Mini 실습: Kernel 수를 바꾸면?
# ============================================================

import torch
import torch.nn as nn


# ------------------------------------------------------------
# Step 1. 기본 입력 Tensor 준비
# ------------------------------------------------------------

print("=" * 60)
print("Step 1. 기본 입력 Tensor 준비")
print("=" * 60)

# MNIST Batch와 같은 형태의 가상 데이터
x = torch.randn(64, 1, 28, 28)

print("Input Shape:", x.shape)

print("\nShape 해석")
print("Batch   :", x.shape[0])
print("Channel :", x.shape[1])
print("Height  :", x.shape[2])
print("Width   :", x.shape[3])

print("\n한 문장으로 읽기")
print("→ 28 x 28 크기의 흑백 이미지 64장이 들어 있습니다.")


# ------------------------------------------------------------
# Step 2. Kernel 8개인 Conv2d 만들기
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 2. Kernel 8개인 Conv2d 만들기")
print("=" * 60)

conv8 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=1
)

print(conv8)

print("\nConv2d 의미")
print("in_channels  = 1")
print("out_channels = 8")
print("kernel_size  = 3 x 3")
print("stride       = 1")
print("padding      = 1")

print("\n핵심 관계")
print("out_channels = 8")
print("→ Kernel 수      = 8")
print("→ Feature Map 수 = 8")
print("→ Output Channel = 8")


# ------------------------------------------------------------
# Step 3. Kernel 8개로 Forward
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 3. Kernel 8개로 Forward")
print("=" * 60)

out8 = conv8(x)

print("Input Shape :", x.shape)
print("Output Shape:", out8.shape)

print("\nShape 변화")
print("[64, 1, 28, 28]")
print("        ↓")
print("   Conv2d 1 → 8")
print("        ↓")
print("[64, 8, 28, 28]")

print("\n무엇이 바뀌었을까?")
print("Channel : 1 → 8")

print("\n공간 크기")
print("Height : 28 → 28")
print("Width  : 28 → 28")

print("\n※ padding=1을 사용했기 때문에")
print("   이번 실습에서는 Height와 Width가 유지됩니다.")


# ------------------------------------------------------------
# Step 4. Feature Map 8개와 연결하기
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 4. Feature Map 수 확인")
print("=" * 60)

print("Output Shape:", out8.shape)

print("\n[64, 8, 28, 28]")
print("     ↑")
print("     8")
print("     ↓")
print("Output Channel")
print("     =")
print("Feature Map 수")
print("     =")
print("Kernel 수")

print("\n따라서")
print("각 Sample마다 8개의 Feature Map이 존재합니다.")


# ------------------------------------------------------------
# Step 5. Kernel 수를 16개로 변경
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 5. Kernel 수를 8 → 16으로 변경")
print("=" * 60)

conv16 = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3,
    stride=1,
    padding=1
)

print(conv16)

print("\n변경한 부분")
print("out_channels : 8 → 16")

print("\n실행하기 전에 예상해 보기")
print("Input Shape : [64, 1, 28, 28]")
print("Conv2d      : 1 → 16")
print("예상 Output : [64, 16, 28, 28]")


# ------------------------------------------------------------
# Step 6. Kernel 16개로 Forward
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 6. Kernel 16개로 Forward")
print("=" * 60)

out16 = conv16(x)

print("Kernel 8  :", out8.shape)
print("Kernel 16 :", out16.shape)

print("\nShape 비교")
print("[64, 8, 28, 28]")
print("        ↓")
print("[64, 16, 28, 28]")

print("\n변화한 부분")
print("Output Channel : 8 → 16")
print("Feature Map 수 : 8 → 16")
print("Kernel 수      : 8 → 16")


# ------------------------------------------------------------
# Step 7. 비교 표 형태로 출력
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 7. Kernel 수에 따른 결과 비교")
print("=" * 60)

print(f"{'설정':<20} {'Kernel 수':<12} {'Feature Map 수':<16} {'Output Shape'}")
print("-" * 75)

print(
    f"{'Conv2d(1, 8, 3)':<20} "
    f"{8:<12} "
    f"{8:<16} "
    f"{list(out8.shape)}"
)

print(
    f"{'Conv2d(1, 16, 3)':<20} "
    f"{16:<12} "
    f"{16:<16} "
    f"{list(out16.shape)}"
)


# ------------------------------------------------------------
# Step 8. Kernel 수를 32개로 변경
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 8. Kernel 수를 32개로 변경")
print("=" * 60)

conv32 = nn.Conv2d(
    in_channels=1,
    out_channels=32,
    kernel_size=3,
    stride=1,
    padding=1
)

out32 = conv32(x)

print("Output Shape:", out32.shape)

print("\n해석")
print("out_channels = 32")
print("→ Kernel 수      = 32")
print("→ Feature Map 수 = 32")
print("→ Output Channel = 32")


# ------------------------------------------------------------
# Step 9. 8 → 16 → 32 한 번에 비교
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 9. 8 → 16 → 32 한 번에 비교")
print("=" * 60)

print("Input Shape :", x.shape)
print()

print("Kernel  8 :", out8.shape)
print("Kernel 16 :", out16.shape)
print("Kernel 32 :", out32.shape)

print("\n핵심 비교")
print("""
out_channels

 8        16        32
 ↓         ↓         ↓

Kernel 수

 8        16        32
 ↓         ↓         ↓

Feature Map 수

 8        16        32
 ↓         ↓         ↓

Output Channel

 8        16        32
""")


# ------------------------------------------------------------
# Step 10. 왜 Height와 Width는 그대로일까?
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 10. Height와 Width 확인")
print("=" * 60)

print("이번 실습의 Conv2d 설정")
print("kernel_size = 3")
print("stride      = 1")
print("padding     = 1")

print("\n공간 크기 변화")
print("28 x 28")
print("   ↓")
print("Conv2d")
print("   ↓")
print("28 x 28")

print("\n이번 실습에서는 Channel 변화에 집중합니다.")
print("Height와 Width 변화는 Part 4 - Stride와 Padding에서 자세히 다룹니다.")


# ------------------------------------------------------------
# Step 11. 추가 실험
# out_channels = 4, 8, 16, 32
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 11. 여러 out_channels 값 비교")
print("=" * 60)

channel_list = [4, 8, 16, 32]

for out_channels in channel_list:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=out_channels,
        kernel_size=3,
        stride=1,
        padding=1
    )

    output = conv(x)

    print(
        f"out_channels = {out_channels:>2} "
        f"→ Output Shape = {output.shape}"
    )


# ------------------------------------------------------------
# Step 12. 교육생 도전 문제
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 12. 교육생 도전 문제")
print("=" * 60)


# 문제 1
print("\n[문제 1]")
print("nn.Conv2d(1, 4, 3, padding=1)")
print("Input : [64, 1, 28, 28]")
print("Output Channel은?")
print("정답 → 4")
print("Output Shape → [64, 4, 28, 28]")


# 문제 2
print("\n[문제 2]")
print("nn.Conv2d(1, 32, 3, padding=1)")
print("Feature Map은 몇 개?")
print("정답 → 32개")


# 문제 3
print("\n[문제 3]")
print("nn.Conv2d(1, 64, 3, padding=1)")
print("Output Channel은?")
print("정답 → 64")


# ------------------------------------------------------------
# Step 13. 실제 코드로 도전 문제 확인
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 13. 도전 문제 실제 실행")
print("=" * 60)

conv4 = nn.Conv2d(
    1,
    4,
    kernel_size=3,
    padding=1
)

conv64 = nn.Conv2d(
    1,
    64,
    kernel_size=3,
    padding=1
)

out4 = conv4(x)
out64 = conv64(x)

print("out_channels = 4")
print("Output Shape :", out4.shape)

print()

print("out_channels = 64")
print("Output Shape :", out64.shape)


# ------------------------------------------------------------
# Step 14. 실습 결과 기록
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 14. 실습 결과 기록")
print("=" * 60)

result_channels = [4, 8, 16, 32]

for c in result_channels:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=c,
        kernel_size=3,
        padding=1
    )

    output = conv(x)

    print(
        f"out_channels={c:<2} | "
        f"Feature Map={c:<2} | "
        f"Output Shape={list(output.shape)}"
    )


# ------------------------------------------------------------
# Step 15. 최종 Check
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Part 3 Mini 실습 Check")
print("=" * 60)

print("Q1. Conv2d(1, 8, 3)의 8은?")
print("A1. Output Channel")

print()

print("Q2. out_channels=8이면 Feature Map은?")
print("A2. 8개")

print()

print("Q3. out_channels=16이면 Feature Map은?")
print("A3. 16개")

print()

print("Q4. Kernel 수가 증가하면 무엇이 증가하는가?")
print("A4. Feature Map 수와 Output Channel 수")


# ------------------------------------------------------------
# Step 16. 최종 핵심 관계
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("최종 핵심 관계")
print("=" * 60)

print("""
nn.Conv2d(1, 8, 3)
          ↓
    out_channels = 8
          ↓
       Kernel 8개
          ↓
   Feature Map 8개
          ↓
   Output Channel = 8


out_channels
8 → 16 → 32

        ↓

Kernel 수
8 → 16 → 32

        ↓

Feature Map 수
8 → 16 → 32

        ↓

Output Channel
8 → 16 → 32
""")

print("=" * 60)
print("실습 마무리")
print("=" * 60)

print(
    "Conv2d의 out_channels를 바꾸면 "
    "Kernel의 수가 바뀌고, "
    "그만큼 Feature Map과 Output Channel의 수도 함께 바뀝니다."
)