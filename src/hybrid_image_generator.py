# ------------------------------------------------------------
# Experiment 3: Hybrid Image Generator (with user & save options)
# ------------------------------------------------------------
# Author : Your Name
# Subject: Digital Image Processing (IT312)
# Reference: Gonzalez & Woods - Ch.3 & Ch.4
# ------------------------------------------------------------

from PIL import Image, ImageFilter
import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog, messagebox

# Hide main Tkinter window
root = Tk()
root.withdraw()

try:
    # ---------- Step 1: Ask user for input images ----------
    use_own = messagebox.askyesno(
        "Image Choice",
        "Do you want to use your own two images?\n(Click 'No' for default person1.jpg and person2.jpg)"
    )

    if use_own:
        img1_path = filedialog.askopenfilename(
            title="Select first image (Low Frequency Base)",
            filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.bmp")]
        )
        img2_path = filedialog.askopenfilename(
            title="Select second image (High Frequency Detail)",
            filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.bmp")]
        )
        if not img1_path or not img2_path:
            raise Exception("❌ Both images must be selected.")
    else:
        img1_path = "../images/person1.jpg"
        img2_path = "../images/person2.jpg"

    # ---------- Step 2: Load and resize ----------
    img1 = Image.open(img1_path).convert("L")   # low-frequency base
    img2 = Image.open(img2_path).convert("L")   # high-frequency detail

    img1 = img1.resize((400, 400))
    img2 = img2.resize((400, 400))

    # ---------- Step 3: Apply Gaussian blur to get low frequencies ----------
    low_freq = img1.filter(ImageFilter.GaussianBlur(radius=10))

    # ---------- Step 4: Extract high frequencies ----------
    blurred2 = img2.filter(ImageFilter.GaussianBlur(radius=5))
    high_freq_np = np.array(img2, dtype=float) - np.array(blurred2, dtype=float)
    high_freq_np = (high_freq_np - high_freq_np.min()) / (high_freq_np.max() - high_freq_np.min()) * 255
    high_freq = Image.fromarray(high_freq_np.astype('uint8'))

    # ---------- Step 5: Combine low and high frequencies ----------
    low_np = np.array(low_freq, dtype=float)
    hybrid_np = 0.6 * low_np + 0.4 * high_freq_np
    hybrid_np = np.clip(hybrid_np, 0, 255).astype('uint8')
    hybrid = Image.fromarray(hybrid_np)
    hybrid.show()

    # ---------- Step 6: Display all stages ----------
    fig, axes = plt.subplots(1, 4, figsize=(16, 5))
    titles = [
        "Original Image 1 (Low Base)",
        "Original Image 2 (High Detail)",
        "Low-pass Filtered",
        "Hybrid Image"
    ]
    imgs = [img1, img2, low_freq, hybrid]

    for ax, im, title in zip(axes, imgs, titles):
        ax.imshow(im, cmap='gray')
        ax.set_title(title)
        ax.axis('off')

    plt.tight_layout()
    plt.show()

    # ---------- Step 7: Ask if user wants to save ----------
    save_choice = messagebox.askyesno("Save Output", "Do you want to save the hybrid image?")
    if save_choice:
        folder = filedialog.askdirectory(title="Select folder to save image")
        if folder:
            hybrid.save(f"{folder}/hybrid_image_output.jpg")
            messagebox.showinfo("Success", f"✅ Image saved in:\n{folder}")
        else:
            messagebox.showinfo("Cancelled", "❌ Save cancelled.")
    else:
        messagebox.showinfo("Info", "Image not saved.")

except Exception as e:
    messagebox.showerror("Error", str(e))
