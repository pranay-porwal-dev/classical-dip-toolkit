# ------------------------------------------------------------
# Experiment 1: Pencil Sketch Effect (with user & save options)
# ------------------------------------------------------------
# Author : Your Name
# Subject: Digital Image Processing (IT312)
# Reference: Gonzalez & Woods - Ch.3, Ch.6
# ------------------------------------------------------------

from PIL import Image, ImageFilter
import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog, messagebox

# Hide main Tkinter window
root = Tk()
root.withdraw()

try:
    # Step 1: Ask for image source
    use_own = messagebox.askyesno(
        "Image Choice",
        "Do you want to use your own image?\n(Click 'No' for default image.jpg)"
    )

    if use_own:
        path = filedialog.askopenfilename(
            title="Select your image",
            filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.bmp")]
        )
        if not path:
            raise Exception("No image selected.")
    else:
        path = "../images/male.jpg"

    # Step 2: Read the image
    img = Image.open(path).convert("RGB")

    # Step 3: Convert to grayscale
    gray = img.convert("L")
    gray_np = np.array(gray)

    # Step 4: Invert the grayscale
    inverted = 255 - gray_np

    # Step 5: Apply Gaussian Blur
    blurred = Image.fromarray(inverted).filter(ImageFilter.GaussianBlur(radius=8))
    blurred_np = np.array(blurred)

    # Step 6: Create pencil sketch using color dodge
    sketch_np = np.clip(gray_np / (255 - blurred_np + 1e-5) * 255, 0, 255).astype('uint8')
    sketch = Image.fromarray(sketch_np)

    # Step 7: Display all stages
    titles = ['Original', 'Grayscale', 'Inverted', 'Blurred', 'Pencil Sketch']
    images = [img, gray, Image.fromarray(inverted), blurred, sketch]

    plt.figure(figsize=(15, 4))
    for i in range(5):
        plt.subplot(1, 5, i + 1)
        cmap = 'gray' if i > 0 else None
        plt.imshow(images[i], cmap=cmap)
        plt.title(titles[i])
        plt.axis('off')
    plt.tight_layout()
    plt.show()

    # Step 8: Ask user whether to save
    save_choice = messagebox.askyesno("Save Image", "Do you want to save the sketch?")
    if save_choice:
        save_path = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            filetypes=[("JPEG Image", "*.jpg")],
            title="Save sketch as"
        )
        if save_path:
            sketch.save(save_path)
            messagebox.showinfo("Success", f"✅ Image saved as {save_path}")
        else:
            messagebox.showinfo("Cancelled", "❌ Save cancelled.")
    else:
        messagebox.showinfo("Info", "Image not saved.")

except Exception as e:
    messagebox.showerror("Error", str(e))
