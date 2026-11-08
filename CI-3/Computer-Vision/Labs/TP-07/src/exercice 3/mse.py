import cv2
import numpy as np

original = cv2.cvtColor(cv2.imread("image.jpeg"), cv2.COLOR_BGR2GRAY)
noisy = cv2.cvtColor(cv2.imread("noisy.jpg"), cv2.COLOR_BGR2GRAY)
median = cv2.cvtColor(cv2.imread("median.jpg"), cv2.COLOR_BGR2GRAY)
mean = cv2.cvtColor(cv2.imread("mean.jpg"), cv2.COLOR_BGR2GRAY)
gaussian = cv2.cvtColor(cv2.imread("gaussian.jpg"), cv2.COLOR_BGR2GRAY)

def mse(img1, img2):
    return np.mean((img1.astype(float) - img2.astype(float)) ** 2)

print("vs Noisy:")
print("MSE moyenneur:", mse(noisy, mean))
print("MSE gaussien:", mse(noisy, gaussian))
print("MSE médian:", mse(noisy, median))

print()

print("vs Original:")
print("MSE moyenneur:", mse(original, mean))
print("MSE gaussien:", mse(original, gaussian))
print("MSE médian:", mse(original, median))
