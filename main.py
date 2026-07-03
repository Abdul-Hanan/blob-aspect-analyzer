import cv2
import numpy as np
import os

def generate_synthetic_image(width=600, height=400):
    """
    Generates a synthetic image with multiple white shapes on a black background.
    This helps in testing the "largest contour" logic.
    """
    img = np.zeros((height, width, 3), dtype=np.uint8)
    
    # Draw a large white circle
    center_circle = (width // 3, height // 2)
    radius_circle = min(width, height) // 4
    cv2.circle(img, center_circle, radius_circle, (255, 255, 255), -1)

    # Draw a medium white rectangle
    rect_x1 = width // 2 + 50
    rect_y1 = height // 3
    rect_x2 = rect_x1 + width // 5
    rect_y2 = rect_y1 + height // 4
    cv2.rectangle(img, (rect_x1, rect_y1), (rect_x2, rect_y2), (255, 255, 255), -1)

    # Draw a small white square
    small_sq_x = width - 100
    small_sq_y = height - 100
    cv2.rectangle(img, (small_sq_x, small_sq_y), (small_sq_x + 30, small_sq_y + 30), (255, 255, 255), -1)

    return img

def main():
    print("Starting Blob Aspect Analyzer...")

    # 1. Generate a synthetic image for demonstration
    input_image = generate_synthetic_image()
    input_filename = "input_generated.png"
    cv2.imwrite(input_filename, input_image)
    print(f"Generated input image saved as: {input_filename}")

    # 2. Convert the image to grayscale
    gray_image = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
    print("Converted image to grayscale.")

    # 3. Apply Otsu's thresholding to create a binary image
    # cv2.THRESH_BINARY_INV could also be used depending on whether foreground is dark or light
    # Here, our foreground is light (white), so THRESH_BINARY is appropriate.
    # The first return value is the optimal threshold value, which we don't need directly.
    _, binary_image = cv2.threshold(gray_image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    binary_filename = "output_binary.png"
    cv2.imwrite(binary_filename, binary_image)
    print(f"Applied Otsu's thresholding, binary image saved as: {binary_filename}")

    # 4. Find contours in the binary image
    # RETR_EXTERNAL retrieves only the extreme outer contours, which is good for distinct objects.
    # CHAIN_APPROX_SIMPLE compresses horizontal, vertical, and diagonal segments.
    contours, _ = cv2.findContours(binary_image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    print(f"Found {len(contours)} contours.")

    if not contours:
        print("No contours found. Exiting.")
        return

    # 5. Find the largest contour based on area
    largest_contour = None
    max_area = 0

    for contour in contours:
        area = cv2.contourArea(contour)
        if area > max_area:
            max_area = area
            largest_contour = contour
    
    if largest_contour is None or max_area == 0:
        print("No sufficiently large foreground contour found. Exiting.")
        return

    print(f"Largest contour identified with area: {max_area:.2f} pixels.")

    # 6. Get the bounding box of the largest contour
    x, y, w, h = cv2.boundingRect(largest_contour)

    # 7. Calculate the aspect ratio
    aspect_ratio = 0.0
    if h != 0: # Prevent division by zero if height is somehow 0
        aspect_ratio = float(w) / h
    
    print(f"Largest contour bounding box: x={x}, y={y}, width={w}, height={h}")
    print(f"Largest contour aspect ratio: {aspect_ratio:.2f}")

    # 8. Draw the bounding box on a copy of the original image
    output_image_with_bbox = input_image.copy()
    # Draw a green rectangle with a thickness of 2 pixels
    cv2.rectangle(output_image_with_bbox, (x, y), (x + w, y + h), (0, 255, 0), 2)
    
    # 9. Save the output image with the bounding box drawn
    output_filename_bbox = "output_with_bbox.png"
    cv2.imwrite(output_filename_bbox, output_image_with_bbox)
    print(f"Output image with largest contour's bounding box saved as: {output_filename_bbox}")
    print("Processing complete.")

if __name__ == "__main__":
    main()