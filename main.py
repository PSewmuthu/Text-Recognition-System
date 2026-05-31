import pytesseract
from PIL import Image, ImageFilter, ImageEnhance

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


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


if __name__ == "__main__":
    import os

    # Extract text for all images in the 'data' directory
    for filename in os.listdir('data'):
        if filename.endswith('.jpg') or filename.endswith('.png'):
            image_path = os.path.join('data', filename)

            print(f"\n\nExtracting text from {filename}")
            text = normal_extract(image_path)

            if text.strip() == "":
                print(
                    "No text found with normal extraction. Trying enhanced extraction...")
                text = enhanced_extract(image_path)

            print(f"Extracted Text:\n{text}")
