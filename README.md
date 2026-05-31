# Text Recognition System

This project is a simple text recognition system built as part of a 1 month AI Engineering internship project under Decodelabs.

It uses Python and Tesseract OCR to extract text from image files stored in the `data/` folder. The script first tries normal OCR extraction and, if no text is found, it falls back to an enhanced image-processing pipeline to improve recognition results.

## Features

- Reads images from the `data/` directory
- Extracts text from `.jpg`, `.JPG`, and `.png` files
- Uses a normal OCR pass first
- Uses an enhanced OCR pass with grayscale conversion, noise reduction, and contrast improvement when needed
- Prints the extracted text to the console

## Requirements

- Python 3.x
- `pytesseract` Python package
- Pillow (`PIL`) Python package
- Tesseract OCR installed on the computer

## Important Tesseract Setup

This project requires the Tesseract OCR engine to be installed separately on your PC. Installing `pytesseract` with pip is not enough by itself because `pytesseract` is only a Python wrapper.

Install Tesseract OCR on Windows and make sure the executable is available at:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

If Tesseract is installed in a different location, update the path in `main.py` accordingly.

## Installation

1. Create and activate a virtual environment.
2. Install the Python dependencies:

```bash
pip install -r requirements.txt
```

3. Install Tesseract OCR on your machine.
4. Verify the `tesseract_cmd` path in `main.py` matches your local installation.

## Usage

Place the images you want to process inside the `data/` folder, then run:

```bash
python main.py
```

The script will loop through the images in `data/`, extract text from each one, and print the results in the terminal.

## Project Structure

```text
.
├── main.py
└── data/
```

## Notes

- The script currently processes image files directly from the `data/` folder.
- If the OCR output is empty, the enhanced extraction method is used automatically.
- This project was completed as part of the Decodelabs AI Engineering 1 month internship.
