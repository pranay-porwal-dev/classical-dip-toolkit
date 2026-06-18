# ------------------------------------------------------------
# Experiment 2: Color Mood Enhancer (with user & save options)
# ------------------------------------------------------------
# Author : Your Name
# Subject: Digital Image Processing (IT312)
# Reference: Gonzalez & Woods - Ch.3, Ch.6
# ------------------------------------------------------------

from PIL import Image, ImageEnhance
import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog, messagebox

# Hide main Tkinter window
root = Tk()
root.withdraw()

def apply_mood(img, mode="warm"):
    """Applies different color moods to an RGB image."""
    if mode == "warm":
        # Stronger warmth with golden tones (same as GUI version)
        img = ImageEnhance.Color(img).enhance(1.5)
        img = ImageEnhance.Brightness(img).enhance(1.15)

        np_img = np.array(img, dtype=np.float32)
        np_img[..., 0] *= 1.20   # Boost red
        np_img[..., 1] *= 1.10   # Slightly boost green
        np_img[..., 2] *= 0.90   # Reduce blue (warmer)

        # Gentle vignette for center warmth
        h, w, _ = np_img.shape
        Y, X = np.ogrid[:h, :w]
        center_y, center_x = h / 2, w / 2
        dist = np.sqrt((X - center_x) ** 2 + (Y - center_y) ** 2)
        mask = 1 - (dist / dist.max()) * 0.2
        np_img *= mask[..., np.newaxis]

        np_img = np.clip(np_img, 0, 255).astype(np.uint8)
        result = Image.fromarray(np_img)

    elif mode == "cool":
        img = ImageEnhance.Color(img).enhance(0.9)
        img = ImageEnhance.Brightness(img).enhance(0.9)
        np_img = np.array(img, dtype=np.float32)
        np_img[..., 2] *= 1.25  # Boost blue
        np_img = np.clip(np_img, 0, 255).astype(np.uint8)
        result = Image.fromarray(np_img)

    elif mode == "dreamy":
        img = ImageEnhance.Contrast(img).enhance(0.8)
        img = ImageEnhance.Color(img).enhance(1.3)
        img = ImageEnhance.Brightness(img).enhance(1.3)
        np_img = np.array(img, dtype=np.float32)
        np_img[..., 0] *= 1.05  # Pink tint
        np_img[..., 2] *= 0.95  # Less blue
        np_img = np.clip(np_img, 0, 255).astype(np.uint8)
        result = Image.fromarray(np_img)
    else:
        raise ValueError("❌ Unknown mode. Choose from: warm, cool, dreamy")

    return result

# ---------- Main ----------
if __name__ == "__main__":
    try:
        # Ask for image source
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
            path = "../images/parrot.jpg"

        img = Image.open(path).convert("RGB")

        # Apply moods
        warm = apply_mood(img.copy(), "warm")
        cool = apply_mood(img.copy(), "cool")
        dreamy = apply_mood(img.copy(), "dreamy")

        # Display all in one window
        fig, axes = plt.subplots(1, 4, figsize=(16, 6))
        titles = ["Original", "Warm Mood", "Cool Mood", "Dreamy Mood"]
        imgs = [img, warm, cool, dreamy]

        for ax, im, title in zip(axes, imgs, titles):
            ax.imshow(im)
            ax.set_title(title)
            ax.axis("off")

        plt.tight_layout()
        plt.show()

        # Ask whether to save
        save_choice = messagebox.askyesno("Save Outputs", "Do you want to save the processed images?")
        if save_choice:
            folder = filedialog.askdirectory(title="Select folder to save images")
            if folder:
                warm.save(f"{folder}/color_mood_warm_output.jpg")
                cool.save(f"{folder}/color_mood_cool_output.jpg")
                dreamy.save(f"{folder}/color_mood_dreamy_output.jpg")
                messagebox.showinfo("Success", f"✅ Images saved in:\n{folder}")
            else:
                messagebox.showinfo("Cancelled", "❌ Save cancelled.")
        else:
            messagebox.showinfo("Info", "Images not saved.")

    except Exception as e:
        messagebox.showerror("Error", str(e))
