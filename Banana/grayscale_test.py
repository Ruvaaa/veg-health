import cv2
import matplotlib.pyplot as plt
import os

images = []

path = "C:\\pythonProjects\\DeepLearning\\VegHealth\\Banana\\data\\Banana__Rotten"


for image in os.listdir(path):
    image_path = os.path.join(path, image)
    img = cv2.imread(image_path)
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    images.append(gray_img)


"""paths = "C:\\pythonProjects\\DeepLearning\\VegHealth\\Banana\\data\\Banana__Rotten\\vertical_flip_Screen Shot 2018-06-12 at 9.27.52 PM.png"

img = cv2.imread(paths)"""



plt.figure(figsize = (10, 10))
for i in range (20):
    plt.subplot(4,5, i+1)
    plt.imshow(images[i], cmap = "gray")
    plt.title(f"Imgae {i+1}")
    plt.axis("off")

plt.show()