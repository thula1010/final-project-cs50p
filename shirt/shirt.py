from sys import argv, exit
from PIL import Image, ImageOps
from os.path import splitext


EXTENSIONS = (".jpg", ".jpeg", ".png")


def main():
    input_image, output_name = validate_arguments()

    shirt = validate_image("shirt.png")
    muppet = validate_image(input_image)

    result = overlay_images(shirt, muppet)

    result.save(output_name)


def validate_arguments() -> tuple:
    if len(argv) != 3:
        exit("Usage: python shirt.py before.png after.png")

    input_extension = splitext(argv[1])[1]
    output_extension = splitext(argv[2])[1]

    if (
        not input_extension in EXTENSIONS
        or not output_extension in EXTENSIONS
        or input_extension != output_extension
    ):
        exit("Invalid or Missing Arguments")

    else:
        return argv[1], argv[2]


def overlay_images(shirt, muppet):
    muppet_result = ImageOps.fit(image=muppet, size=shirt.size)
    muppet_result.paste(im=shirt, mask=shirt)
    return muppet_result


def validate_image(image_file):
    try:
        return Image.open(image_file)
    except FileNotFoundError:
        exit("Image does not exist")


if __name__ == "__main__":
    main()
