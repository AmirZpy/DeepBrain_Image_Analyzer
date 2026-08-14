from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


def load_image(path):
    return Image.open(path)


def analyze_image(image):
    image_array = np.array(image)

    height = image_array.shape[0]
    width = image_array.shape[1]
    channels = image_array.shape[2]

    print("\n--- Image Information ---")
    print("Shape:", image_array.shape)
    print("Height:", height)
    print("Width:", width)
    print("Channels:", channels)
    print("Pixels:", height * width)
    print("Array Size:", image_array.size)

    return image_array


def analyze_brightness(image_array):

    red = image_array[:, :, 0]
    green = image_array[:, :, 1]
    blue = image_array[:, :, 2]

    print("\n--- Brightness Analysis ---")

    print("Red:", red.mean())
    print("Green:", green.mean())
    print("Blue:", blue.mean())

    print("Overall:", image_array.mean())


def show_images(image_array):

    crop = image_array[200:600, 400:1000]

    gray = image_array.mean(axis=2)

    plt.figure()
    plt.imshow(image_array)
    plt.title("Original Image")
    plt.axis("off")
    plt.show()

    plt.figure()
    plt.imshow(crop)
    plt.title("Cropped Image")
    plt.axis("off")
    plt.show()

    plt.figure()
    plt.imshow(gray, cmap="gray")
    plt.title("Grayscale Image")
    plt.axis("off")
    plt.show()


def main():

    image = load_image("images/landscape.png")

    image_array = analyze_image(image)

    analyze_brightness(image_array)

    show_images(image_array)


if __name__ == "__main__":
    main()