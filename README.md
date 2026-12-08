# Image or Text Recognition Using OCR

## Project Details
- **Internship:** DecodeLabs
- **Project:** Week 2 – Project 4
- **Project Title:** Image or Text Recognition
- **Technology:** Python
- **Project Type:** Artificial Intelligence

## Project Description
This project implements Optical Character Recognition (OCR) using Python. It extracts readable text from images using the Tesseract OCR engine and OpenCV.

## Features
- Load images containing text.
- Convert images into grayscale.
- Apply Gaussian blur and image thresholding.
- Extract text using Tesseract OCR.
- Calculate OCR confidence scores.
- Accept or reject results based on an 80% confidence threshold.
- Save extracted text into a text file.
- Save processed images.

## Technologies Used
- Python
- OpenCV
- Pytesseract
- Tesseract OCR
- NumPy
- Pillow

## Project Structure
```text
AI_PROJECT_4_OCR/
├── images/
│   ├── sample.png
│   └── test.png
├── main.py
├── recognized_text.txt
├── processed_image.png
├── .gitignore
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install opencv-python pytesseract pillow numpy
```

Install Tesseract OCR separately and configure its installation path in `main.py`.

## How to Run

1. Activate the virtual environment.
2. Place input images inside the `images` folder.
3. Run:

```bash
python main.py
```

## Output
The application displays recognized text, calculates OCR confidence, and saves:
- `recognized_text.txt`
- `processed_image.png`

## Learning Outcomes
- Understanding Optical Character Recognition.
- Learning image preprocessing techniques.
- Working with OpenCV and Tesseract OCR.
- Understanding OCR confidence scores.
- Building a practical AI application using Python.

## Internship
Developed as part of the DecodeLabs Artificial Intelligence Internship.