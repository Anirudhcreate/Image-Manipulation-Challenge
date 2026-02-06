import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("example.jpg")


print(f"Original Image Dimensions: {image.shape}")

l = int(input("Enter your preferred window height: "))
b = int(input("Enter your preferred window width: "))

cv2.namedWindow('window', cv2.WINDOW_NORMAL)
cv2.resizeWindow('window', b, l)
cv2.imshow('window', image)
cv2.waitKey(0)
cv2.destroyAllWindows()

(h, w) = image.shape[:2]
center = (w // 2, h // 2)

r = int(input("Enter angle to rotate: "))
M = cv2.getRotationMatrix2D(center, -r, 1.0)
rotated = cv2.warpAffine(image, M, (w, h))

rotated_rgb = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Rotated Image")
plt.show()

brightness = int(input("Enter brightness value: "))
brightness_matrix = np.ones(image.shape, dtype="uint8") * brightness
brighter = cv2.add(image, brightness_matrix)

brighter_rgb = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)
plt.imshow(brighter_rgb)
plt.title("Brighter Image")
plt.show()

image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("RGB Image")
plt.show()

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(gray_image, cmap='gray')
plt.title("Grayscale Image")
plt.show()

cropped_image = image[100:300, 200:400]
cropped_rgb = cv2.cvtColor(cropped_image, cv2.COLOR_BGR2RGB)

plt.imshow(cropped_rgb)
plt.title("Cropped Region")
plt.show()
