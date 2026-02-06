from PIL import Image
import numpy as np


def downsize(source_img, block_size=8, output_img="resized.png"):
    # opens the image
    img = Image.open(source_img).convert("RGB")
    width, height = img.size

    # checks if the image size is divisible by the block size
    if (width % block_size) != 0:
        print(f"Image width not divisible by block size {block_size}.")
        exit()
    if (height % block_size) != 0:
        print(f"Image height not divisible by block size {block_size}.")
        exit()
    new_width = width // block_size
    new_height = height // block_size

    # image to NumPy array
    img_np = np.array(img)

    # creates new array for the resized image
    new_img = np.zeros((new_height, new_width, 3), dtype=np.uint8)

    for y in range(new_height):
        for x in range(new_width):
            # captures the color of the upper-left corner of the block
            pixel_color = img_np[y * block_size, x * block_size]
            new_img[y, x] = pixel_color

    # creates the new image from the NumPy array
    resized_img = Image.fromarray(new_img, 'RGB')
    resized_img.save(output_img)
    print(f"Downsized pixel art saved as '{output_img}'")


if __name__ == '__main__':
    downsize(source_img="pixel_art.png", block_size=4, output_img="downsized_pixel_art.png")
