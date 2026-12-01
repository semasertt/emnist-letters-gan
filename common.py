# Shared code for all notebooks

import torch
import torchvision
import matplotlib.pyplot as plt

letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
z_size = 100
batch_size = 128


def load_data():
    data = torchvision.datasets.EMNIST("data", split="letters", train=True, download=True)
    images = data.data.transpose(1, 2)                  # fix turned images
    images = images.unsqueeze(1).float() / 127.5 - 1    # values from -1 to 1
    labels = data.targets - 1                           # 0 = A, 25 = Z
    return images, labels


def show_images(images, title=""):
    # shows up to 26 images
    images = images.detach().cpu()
    plt.figure(figsize=(13, 2))
    for i in range(min(len(images), 26)):
        plt.subplot(2, 13, i + 1)
        plt.imshow(images[i][0], cmap="gray", vmin=-1, vmax=1)
        plt.axis("off")
    plt.suptitle(title)
    plt.show()
