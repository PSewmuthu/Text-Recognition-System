import pytesseract
from PIL import Image, ImageFilter, ImageEnhance


def normal_extract(image_path):
    # Load the image
    image = Image.open(image_path)

    # Extract text from image
    text = pytesseract.image_to_string(image)

    return text
