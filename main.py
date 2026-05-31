import pytesseract
from PIL import Image, ImageFilter, ImageEnhance


def normal_extract(image_path):
    # Load the image
    image = Image.open(image_path)

    # Extract text from image
    text = pytesseract.image_to_string(image)

    return text


def enhanced_extract(image_path):
    # Load the image
    image = Image.open(image_path)

    # Convert to grayscale
    image = image.convert('L')

    # Apply a median filter to reduce noise
    image = image.filter(ImageFilter.MedianFilter())

    # Enhance the image
    enhancer = ImageEnhance.Contrast(image)
    enhanced_image = enhancer.enhance(2)

    # Extract text from enhanced image
    text = pytesseract.image_to_string(enhanced_image)

    return text
