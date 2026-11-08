import cv2
import matplotlib.pyplot as plt
import numpy as np

image = cv2.imread("image.jpeg")
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

noisy = image.copy()

prob = 0.1

random = np.random.random(noisy.shape[:2])

noisy[random < prob] = 0
noisy[random >= 1-prob/2] = 255

median = cv2.medianBlur(noisy, 5)
gaussian = cv2.GaussianBlur(noisy, (5, 5), 0)
mean = cv2.blur(noisy, (5,5))

plt.figure(figsize=(12, 8))

for i, (img, title) in enumerate([
    (noisy, "noisy.jpg"),
    (median, "median.jpg"),
    (gaussian, "gaussian.jpg"),
    (mean, "mean.jpg")
]):

    plt.subplot(2, 2, i+1)
    plt.imshow(img)
    plt.title(title)
    plt.axis("off")
    image = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    cv2.imwrite(title,image)

plt.show()