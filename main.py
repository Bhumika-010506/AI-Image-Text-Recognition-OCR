import cv2
import pytesseract
import numpy as np
from PIL import Image
import os

# Configure Tesseract OCR path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image_path = "images/test.png"

image = cv2.imread(image_path)

# Resize image to improve OCR accuracy
image = cv2.resize(
    image,
    None,
    fx=2,
    fy=2,
    interpolation=cv2.INTER_CUBIC
)

print("Image resized successfully!")

# Check whether image is loaded successfully
if image is None:
    print("Error: Image not found!")
else:
    print("Image loaded successfully!")

# Convert image to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

print("Image converted to grayscale successfully!")

# Apply Gaussian Blur
blur_image = cv2.GaussianBlur(gray_image, (5, 5), 0)

print("Gaussian blur applied successfully!")


# Apply adaptive thresholding
# Apply Otsu thresholding
_, thresh_image = cv2.threshold(
    blur_image,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)

print("Otsu thresholding applied successfully!")

extracted_text = pytesseract.image_to_string(
    thresh_image,
    lang='eng',
    config='--oem 3 --psm 6'
)

print("\n========== EXTRACTED TEXT ==========")
print(extracted_text)

# Calculate OCR confidence
ocr_data = pytesseract.image_to_data(
    thresh_image,
    output_type=pytesseract.Output.DICT,
    config='--oem 3 --psm 6'
)

confidences = []

for confidence in ocr_data["conf"]:
    if confidence != "-1":
        confidences.append(float(confidence))

if confidences:
    average_confidence = sum(confidences) / len(confidences)
    print("\nAverage OCR Confidence:",
          round(average_confidence, 2), "%")
else:
    print("No text confidence available.")

# Check OCR confidence threshold
if average_confidence >= 80:
    print("OCR Result: ACCEPTED")
    print("Text recognition is successful!")
else:
    print("OCR Result: LOW CONFIDENCE")
    print("Please use a clearer image.")

# Save extracted text into a file
with open("recognized_text.txt", "w", encoding="utf-8") as file:
    file.write(extracted_text)

print("\nExtracted text saved successfully!")

# Save the processed image
cv2.imwrite("processed_image.png", thresh_image)

print("Processed image saved successfully!")

# Display the processed image
cv2.imshow("Processed Image", thresh_image)

cv2.waitKey(0)
cv2.destroyAllWindows()