import cv2
import numpy as np

def create_negative_image(image_path, contrast, brightness, sharpness):
    # Read the image
    image = cv2.imread(image_path)
    
    # Convert the image to its negative
    negative_image = 255 - image
    
    # Adjust contrast and brightness
    negative_image = adjust_contrast_and_brightness(negative_image, contrast, brightness)
    
    # Adjust sharpness
    negative_image = adjust_sharpness(negative_image, sharpness)
    
    # Display the original and negative images
    cv2.imshow('Original Image', image)
    cv2.imshow('Negative Image', negative_image)
    
    # Wait for any key to be pressed
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def adjust_contrast_and_brightness(image, contrast, brightness):
    # Convert image to float32 for arithmetic operations
    float_image = image.astype(np.float32)
    
    # Apply contrast and brightness adjustments
    adjusted_image = contrast * float_image + brightness
    
    # Clip pixel values to the range [0, 255]
    adjusted_image = np.clip(adjusted_image, 0, 255).astype(np.uint8)
    
    return adjusted_image

def adjust_sharpness(image, sharpness):
    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Apply Laplacian filter for edge detection
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    
    # Expand Laplacian to 3 channels for compatibility
    laplacian = cv2.merge([laplacian] * 3)
    
    # Sharpen the image
    sharp = np.clip(image - sharpness * laplacian, 0, 255).astype(np.uint8)
    
    return sharp

def on_trackbar_change(value):
    global contrast, brightness, sharpness
    contrast = value / 100.0
    brightness = value - 50
    create_negative_image(image_path, contrast, brightness, sharpness)

# Replace 'image_path' with the path to your image file
image_path = 'G:/internship/images/crop_to_be/frame_000100.tiff'
contrast = 1.0  # Initial contrast value
brightness = 0  # Initial brightness value
sharpness = 1.0  # Initial sharpness value

# Create a window to display the image
cv2.namedWindow('Negative Image')

# Create trackbars for contrast and brightness
cv2.createTrackbar('Contrast', 'Negative Image', 100, 200, on_trackbar_change)
cv2.createTrackbar('Brightness', 'Negative Image', 50, 100, on_trackbar_change)

# Initial call to display the image
create_negative_image(image_path, contrast, brightness, sharpness)
