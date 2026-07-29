import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

class ColorAdjustmentApp:
    def __init__(self, root, image_path):
        self.root = root
        self.root.title("Color Adjustment App")

        # Load the grayscale image
        self.gray_img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        # Initialize sliders
        self.red_slider = ttk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, command=self.update_rgb_image)
        self.green_slider = ttk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, command=self.update_rgb_image)
        self.blue_slider = ttk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL, command=self.update_rgb_image)

        # Create image label
        self.image_label = tk.Label(root)

        # Pack components
        self.image_label.pack()
        self.red_slider.pack(fill=tk.X, padx=10, pady=5)
        self.green_slider.pack(fill=tk.X, padx=10, pady=5)
        self.blue_slider.pack(fill=tk.X, padx=10, pady=5)

        # Initialize sliders
        self.red_slider.set(255)
        self.green_slider.set(255)
        self.blue_slider.set(255)

        # Update initial RGB image
        self.update_rgb_image()

    def update_rgb_image(self, event=None):
        red_value = self.red_slider.get()
        green_value = self.green_slider.get()
        blue_value = self.blue_slider.get()

        # Create RGB image
        rgb_img = cv2.merge((self.gray_img, self.gray_img, self.gray_img))

        # Apply color adjustments
        rgb_img[:, :, 0] = np.clip(rgb_img[:, :, 0] * red_value / 255, 0, 255)
        rgb_img[:, :, 1] = np.clip(rgb_img[:, :, 1] * green_value / 255, 0, 255)
        rgb_img[:, :, 2] = np.clip(rgb_img[:, :, 2] * blue_value / 255, 0, 255)

        # Convert to PIL format
        rgb_img_pil = Image.fromarray(cv2.cvtColor(rgb_img, cv2.COLOR_BGR2RGB))

        # Convert to PhotoImage format
        rgb_img_tk = ImageTk.PhotoImage(rgb_img_pil)

        # Update image label
        self.image_label.config(image=rgb_img_tk)
        self.image_label.image = rgb_img_tk

def main():
    # Initialize Tkinter
    root = tk.Tk()

    # Create the color adjustment app
    app = ColorAdjustmentApp(root, 'G:/internship/images/crop_to_be/frame_000100.tiff')

    # Run the Tkinter event loop
    root.mainloop()

if __name__ == "__main__":
    main()
