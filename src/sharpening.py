# --------------------------------------------------------------
# DIP Sharpening GUI (PIL ONLY)
# Features:
# ✔ Side-by-side comparison (Original | Processed)
# ✔ Real-time preview on slider movement
# ✔ Gaussian Blur + High-Boost Sharpening
# --------------------------------------------------------------

from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk, ImageFilter
import numpy as np

# --------------------------------------------------------------
# Global variables
# --------------------------------------------------------------
img_original = None
img_display = None


# --------------------------------------------------------------
# Convert PIL ↔ NumPy
# --------------------------------------------------------------
def pil_to_np(img):
    return np.asarray(img).astype("float")

def np_to_pil(arr):
    arr = np.clip(arr, 0, 255)
    arr = arr.astype("uint8")
    return Image.fromarray(arr)


# --------------------------------------------------------------
# SHOW IMAGES SIDE-BY-SIDE (Original | Processed)
# --------------------------------------------------------------
def show_images(original, processed):
    original = original.resize((350, 350))
    processed = processed.resize((350, 350))

    imgtk1 = ImageTk.PhotoImage(original)
    imgtk2 = ImageTk.PhotoImage(processed)

    label_original.imgtk = imgtk1
    label_original.configure(image=imgtk1)

    label_processed.imgtk = imgtk2
    label_processed.configure(image=imgtk2)


# --------------------------------------------------------------
# APPLY SHARPENING (Auto-updates)
# --------------------------------------------------------------
def apply_sharpening(event=None):
    global img_original, img_display

    if img_original is None:
        return

    A = float(scale_A.get())          # High-boost factor
    blur_radius = float(scale_blur.get())  # Gaussian blur radius

    # PIL Gaussian Blur
    blurred = img_original.filter(ImageFilter.GaussianBlur(radius=blur_radius))

    # Convert to NumPy for math
    f = pil_to_np(img_original)
    b = pil_to_np(blurred)

    # High-boost filtering: g = A*f - b
    g = A * f - b

    # Back to PIL
    img_display = np_to_pil(g)

    # Update side-by-side view
    show_images(img_original, img_display)


# --------------------------------------------------------------
# LOAD IMAGE
# --------------------------------------------------------------
def load_image():
    global img_original, img_display

    file_path = filedialog.askopenfilename()

    if file_path:
        img_original = Image.open(file_path).convert("L")  # grayscale
        img_display = img_original.copy()

        show_images(img_original, img_display)


# --------------------------------------------------------------
# TKINTER GUI LAYOUT
# --------------------------------------------------------------
root = Tk()
root.title("DIP Sharpening GUI (PIL Only) - With Live Preview")
root.geometry("900x500")

# Frame for image display
frame_images = Frame(root)
frame_images.pack(side="left", padx=10, pady=10)

label_original = Label(frame_images, text="Original", bd=2, relief="solid")
label_original.pack(pady=5)

label_processed = Label(frame_images, text="Processed", bd=2, relief="solid")
label_processed.pack(pady=5)

# Right-side control panel
frame_controls = Frame(root)
frame_controls.pack(side="right", padx=20)

Button(frame_controls, text="Load Image", command=load_image, width=20).pack(pady=10)

Label(frame_controls, text="High-Boost Factor (A)").pack()
scale_A = Scale(frame_controls, from_=1.0, to=8.0, resolution=0.1,
                orient=HORIZONTAL, length=250, command=apply_sharpening)
scale_A.set(2.0)
scale_A.pack(pady=10)

Label(frame_controls, text="Gaussian Blur Radius").pack()
scale_blur = Scale(frame_controls, from_=0.1, to=10.0, resolution=0.1,
                   orient=HORIZONTAL, length=250, command=apply_sharpening)
scale_blur.set(2.0)
scale_blur.pack(pady=10)

root.mainloop()
