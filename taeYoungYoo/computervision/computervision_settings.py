import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Grayscale 이미지 불러오기
image_path = './like_lenna.png'

image = cv2.imread(
    image_path,
    cv2.IMREAD_GRAYSCALE
)

