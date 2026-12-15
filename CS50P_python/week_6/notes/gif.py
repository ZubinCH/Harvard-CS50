import sys

from PIL import Image


def main():
    images = []

    for arg in sys.argv[1:]:
        images.append(Image.open(arg))

    images[0].save(
        "costumes.gif", save_all=True, append_images=[images[1:]], duration=200, loop=0 
    )

if __name__ == "__main__":
    main()