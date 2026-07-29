import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

class SharpnessAdjustmentApp:
    def __init__(self, root, image_path):
        self.root = root
        self.root.title("Sharpness Adjustment App")

        # Load the image
        self.image = cv2.imread(image_path)

        # Initialize sliders
        self.sharpness_slider = ttk.Scale(root, from_=0, to=2, orient=tk.HORIZONTAL, command=self.update_image)

        # Create image label
        self.image_label = tk.Label(root)

        # Pack components
        self.image_label.pack()
        self.sharpness_slider.pack(fill=tk.X, padx=10, pady=5)

        # Initialize sliders
        self.sharpness_slider.set(1)

        # Update initial image
        self.update_image()

    def update_image(self, event=None):
        sharpness_factor = self.sharpness_slider.get()

        # Apply sharpness adjustment
        sharpened_img = cv2.filter2D(self.image, -1, np.array([[-1, -1, -1],
                                                              [-1,  9 + sharpness_factor, -1],
                                                              [-1, -1, -1]]))

        # Convert to PIL format
        img_pil = Image.fromarray(cv2.cvtColor(sharpened_img, cv2.COLOR_BGR2RGB))

        # Convert to PhotoImage format
        img_tk = ImageTk.PhotoImage(img_pil)

        # Update image label
        self.image_label.config(image=img_tk)
        self.image_label.image = img_tk

def main():
    # Initialize Tkinter
    root = tk.Tk()

    # Create the sharpness adjustment app
    app = SharpnessAdjustmentApp(root, 'G:/internship/images/crop_to_be/frame_000100.tiff')

    # Run the Tkinter event loop
    root.mainloop()

if __name__ == "__main__":
    main()
