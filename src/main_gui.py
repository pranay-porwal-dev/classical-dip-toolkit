# ------------------------------------------------------------
# Combined GUI for all 3 Experiments - Minimal Viva Version (with default image option)
# ------------------------------------------------------------
# Exp 1: Pencil Sketch
# Exp 2: Color Mood Enhancer (All 3 moods)
# Exp 3: Hybrid Image
# ------------------------------------------------------------

import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageFilter, ImageEnhance
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# Utility Functions
# ------------------------------------------------------------

def show_images_side_by_side(img1, img2, title1="Original", title2="Result"):
    plt.figure(figsize=(8,4))
    plt.subplot(1,2,1); plt.imshow(img1, cmap='gray'); plt.title(title1); plt.axis('off')
    plt.subplot(1,2,2); plt.imshow(img2, cmap='gray' if img2.mode=='L' else None)
    plt.title(title2); plt.axis('off')
    plt.tight_layout(); plt.show()

def ask_to_save_image(img, default_name):
    save = messagebox.askyesno("Save Image", "Do you want to save the result image?")
    if save:
        file_path = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            initialfile=default_name,
            filetypes=[("JPEG files", "*.jpg"), ("All files", "*.*")],
            title="Save Image As"
        )
        if file_path:
            img.save(file_path)
            messagebox.showinfo("Saved", f"✅ Image saved at:\n{file_path}")
        else:
            messagebox.showinfo("Cancelled", "❌ Save cancelled.")

# ------------------------------------------------------------
# Experiment 1: Pencil Sketch
# ------------------------------------------------------------
def pencil_sketch():
    try:
        use_own = messagebox.askyesno("Image Choice", "Do you want to use your own image?\n(Click 'No' for default image.jpg)")
        path = filedialog.askopenfilename(title="Select an image") if use_own else "../images/male.jpg"
        if not path: return

        img = Image.open(path).convert("RGB")
        gray = img.convert("L")
        inverted = 255 - np.array(gray)
        blurred = Image.fromarray(inverted).filter(ImageFilter.GaussianBlur(radius=15))
        blurred_np = np.array(blurred)
        gray_np = np.array(gray)
        sketch_np = np.clip(gray_np / (255 - blurred_np + 1e-5) * 255, 0, 255).astype('uint8')
        sketch = Image.fromarray(sketch_np)
        show_images_side_by_side(img, sketch, "Original", "Pencil Sketch")
        ask_to_save_image(sketch, "pencil_sketch_output.jpg")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# ------------------------------------------------------------
# Experiment 2: Color Mood Enhancer (All 3 moods)
# ------------------------------------------------------------
def color_mood():
    try:
        use_own = messagebox.askyesno(
            "Image Choice", 
            "Do you want to use your own image?\n(Click 'No' for default image.jpg)"
        )
        path = filedialog.askopenfilename(title="Select an image") if use_own else "../images/parrot.jpg"
        if not path: return
        img = Image.open(path).convert("RGB")

                # --- Helper to apply moods ---
        def apply_mood(img, mode="warm"):
            if mode == "warm":
                # Stronger warmth with reddish-golden tones
                img = ImageEnhance.Color(img).enhance(1.5)
                img = ImageEnhance.Brightness(img).enhance(1.15)
                np_img = np.array(img, dtype=np.float32)
                # Warm tone shift
                np_img[..., 0] *= 1.20   # Red up
                np_img[..., 1] *= 1.10   # Green up slightly
                np_img[..., 2] *= 0.90   # Blue down
                # Gentle vignette (optional aesthetic)
                h, w, _ = np_img.shape
                Y, X = np.ogrid[:h, :w]
                center_y, center_x = h / 2, w / 2
                dist = np.sqrt((X - center_x)**2 + (Y - center_y)**2)
                mask = 1 - (dist / dist.max()) * 0.2  # darken edges a little
                np_img *= mask[..., np.newaxis]
            elif mode == "cool":
                img = ImageEnhance.Color(img).enhance(0.9)
                img = ImageEnhance.Brightness(img).enhance(0.9)
                np_img = np.array(img, dtype=np.float32)
                np_img[..., 2] *= 1.25
            elif mode == "dreamy":
                img = ImageEnhance.Contrast(img).enhance(0.8)
                img = ImageEnhance.Color(img).enhance(1.3)
                img = ImageEnhance.Brightness(img).enhance(1.3)
                np_img = np.array(img, dtype=np.float32)
                np_img[..., 0] *= 1.05
                np_img[..., 2] *= 0.95
            np_img = np.clip(np_img, 0, 255).astype(np.uint8)
            return Image.fromarray(np_img)


        warm = apply_mood(img.copy(), "warm")
        cool = apply_mood(img.copy(), "cool")
        dreamy = apply_mood(img.copy(), "dreamy")

        # --- Display all together ---
        fig, axes = plt.subplots(1, 4, figsize=(14, 5))
        imgs = [(img, "Original"), (warm, "Warm"), (cool, "Cool"), (dreamy, "Dreamy")]
        for ax, (im, title) in zip(axes, imgs):
            ax.imshow(im)
            ax.set_title(title)
            ax.axis('off')
        plt.tight_layout()
        plt.show()

        # --- Ask to save ---
        save = messagebox.askyesno("Save Images", "Do you want to save all 3 mood images?")
        if save:
            folder = filedialog.askdirectory(title="Select folder to save images")
            if folder:
                warm.save(f"{folder}/color_mood_warm_output.jpg")
                cool.save(f"{folder}/color_mood_cool_output.jpg")
                dreamy.save(f"{folder}/color_mood_dreamy_output.jpg")
                messagebox.showinfo("Saved", f"✅ Images saved to:\n{folder}")
            else:
                messagebox.showinfo("Cancelled", "❌ Save cancelled.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# ------------------------------------------------------------
# Experiment 3: Hybrid Image (updated to match reference file)
# ------------------------------------------------------------
def hybrid_image():
    try:
        use_own = messagebox.askyesno(
            "Image Choice", 
            "Do you want to use your own two images?\n(Click 'No' for defaults person1.jpg & person2.jpg)"
        )
        if use_own:
            messagebox.showinfo("Select 2 Images", "Select two images one after another.")
            path1 = filedialog.askopenfilename(title="Select base (low freq) image")
            if not path1: return
            path2 = filedialog.askopenfilename(title="Select detail (high freq) image")
            if not path2: return
        else:
            path1, path2 = "../images/person1.jpg", "../images/person2.jpg"

        # ---- Step 1: Load and resize ----
        img1 = Image.open(path1).convert("L").resize((400, 400))
        img2 = Image.open(path2).convert("L").resize((400, 400))

        # ---- Step 2: Low-pass filter (Gaussian blur) ----
        low_freq = img1.filter(ImageFilter.GaussianBlur(radius=10))

        # ---- Step 3: Extract high frequencies ----
        blurred2 = img2.filter(ImageFilter.GaussianBlur(radius=5))
        high_freq_np = np.array(img2, dtype=float) - np.array(blurred2, dtype=float)
        high_freq_np = (high_freq_np - high_freq_np.min()) / (high_freq_np.max() - high_freq_np.min()) * 255
        high_freq = Image.fromarray(high_freq_np.astype('uint8'))

        # ---- Step 4: Combine low and high frequencies ----
        low_np = np.array(low_freq, dtype=float)
        hybrid_np = 0.4 * low_np + 0.6 * high_freq_np
        hybrid_np = np.clip(hybrid_np, 0, 255).astype('uint8')
        hybrid = Image.fromarray(hybrid_np)

        # ---- Step 5: Display all stages ----
        fig, axes = plt.subplots(1, 3, figsize=(10, 5))
        imgs = [
            (img1, "Image 1 (Low Base)"),
            (img2, "Image 2 (High Detail)"),
            (hybrid, "Hybrid Image")
        ]
        for ax, (im, title) in zip(axes, imgs):
            ax.imshow(im, cmap='gray')
            ax.set_title(title)
            ax.axis('off')
        plt.tight_layout()
        plt.show()

        # ---- Step 6: Save (optional) ----
        ask_to_save_image(hybrid, "hybrid_image_output.jpg")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ------------------------------------------------------------
# GUI Layout
# ------------------------------------------------------------
root = tk.Tk()
root.title("DIP Project - Image Processing Experiments")
root.geometry("420x300")
root.resizable(False, False)

tk.Label(root, text="🎨 Digital Image Processing Project", font=("Segoe UI", 14, "bold")).pack(pady=10)
tk.Label(root, text="Select an experiment to run:", font=("Segoe UI", 11)).pack(pady=5)

tk.Button(root, text="🖋️ Pencil Sketch (Exp 1)", width=30, command=pencil_sketch).pack(pady=8)
tk.Button(root, text="🌈 Color Mood Enhancer (Exp 2)", width=30, command=color_mood).pack(pady=8)
tk.Button(root, text="🔀 Hybrid Image Generator (Exp 3)", width=30, command=hybrid_image).pack(pady=8)

tk.Label(root, text="Developed by Pranay Porwal", font=("Segoe UI", 9, "italic")).pack(side="bottom", pady=10)
root.mainloop()
