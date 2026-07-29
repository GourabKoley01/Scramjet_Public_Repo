import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

class BorderDetectionApp:
    def __init__(self, root, image_path):
        self.root = root
        self.root.title("Border Detection App")

        # Load the image
        self.image = cv2.imread(image_path)

        # Initialize slider for Canny threshold
        self.threshold_slider = ttk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, command=self.update_image)

        # Create image label
        self.image_label = tk.Label(root)

        # Pack components
        self.image_label.pack()
        self.threshold_slider.pack(fill=tk.X, padx=10, pady=5)

        # Initialize slider
        self.threshold_slider.set(100)  # Initial threshold value

        # Update initial image
        self.update_image()

    def update_image(self, event=None):
        threshold = self.threshold_slider.get()

        # Convert image to grayscale
        gray_img = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)

        # Apply Canny edge detection
        edges = cv2.Canny(gray_img, threshold, threshold * 2)

        # Convert edges to BGR format for display
        edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

        # Combine original image with edges
        result = cv2.addWeighted(self.image, 0.7, edges_bgr, 0.3, 0)

        # Convert image to PIL format
        img_pil = Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))

        # Convert to PhotoImage format
        img_tk = ImageTk.PhotoImage(img_pil)

        # Update image label
        self.image_label.config(image=img_tk)
        self.image_label.image = img_tk

def main():
    # Initialize Tkinter
    root = tk.Tk()

    # Create the border detection app
    app = BorderDetectionApp(root, 'G:\internship\images\cases\images-20240410T052348Z-001\images\DFI\Mr0.002 4/frame_000100.tiff')

    # Run the Tkinter event loop
    root.mainloop()

if __name__ == "__main__":
    main()
