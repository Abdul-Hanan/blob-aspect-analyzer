# Blob Aspect Analyzer

Identifies the largest binary blob in an image and reports its aspect ratio.

## What it does

This script performs the following steps on a generated synthetic image:
1.  Generates a sample color image with multiple white shapes.
2.  Converts the image to grayscale.
3.  Applies Otsu's thresholding to create a binary image, separating foreground from background.
4.  Finds all external contours (blobs) in the binary image.
5.  Identifies the contour with the largest area.
6.  Calculates the bounding box and aspect ratio (width / height) of the largest contour.
7.  Saves the binary image and the original image with the largest contour's bounding box drawn on it.
8.  Prints the bounding box coordinates and aspect ratio to the console.

All visual outputs are saved to files, ensuring it runs correctly on headless servers without a display.

## How to run

1.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the script**:
    ```bash
    python main.py
    ```

The script will generate `input_generated.png`, `output_binary.png`, and `output_with_bbox.png` in the current directory, and print analysis results to your console.