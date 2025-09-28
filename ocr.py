import pytesseract
from PIL import Image
import re
import os
import argparse

def extract_amount(image_path):
    """
    Extracts a monetary amount from an image using OCR.

    Args:
        image_path (str): The path to the image file.

    Returns:
        str: The extracted amount as a string, or None if no amount is found.
    """
    if not os.path.exists(image_path):
        return f"Error: Image file not found at {image_path}"

    try:
        # Open the image file
        img = Image.open(image_path)

        # Use Tesseract to do OCR on the image, specifying Chinese (Simplified)
        text = pytesseract.image_to_string(img, lang='chi_sim')

        print("--- Extracted Text ---")
        print(text)
        print("----------------------")

        # Use regex to find the monetary amount.
        # This regex looks for a number that can be negative, has comma separators for thousands,
        # and two decimal places.
        # Example formats it can find: 1,500.00, -1,500.00, 500.00
        amount_pattern = re.compile(r'[-]?\d{1,3}(?:,\d{3})*\.\d{2}')

        amounts_found = amount_pattern.findall(text)

        if amounts_found:
            # Let's assume the most prominent amount is the one we want.
            # Often, this is the first one found or the one with the largest absolute value.
            # For this specific image, the first one should be correct.
            return amounts_found[0]
        else:
            return "No amount found in the image."

    except Exception as e:
        return f"An error occurred: {e}"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Extract monetary amount from an image.')
    parser.add_argument('image_file', type=str, help='The path to the image file.')
    args = parser.parse_args()

    extracted_amount = extract_amount(args.image_file)

    print(f"\nExtracted Amount: {extracted_amount}")