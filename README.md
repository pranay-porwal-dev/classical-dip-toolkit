# Classical Digital Image Processing (DIP) Toolkit 🎨

A modular, desktop GUI dashboard built natively in Python using Tkinter, NumPy, and Pillow. The platform provides a hands-on laboratory environment executing foundational spatial and frequency domain image processing pipelines, demonstrating vector math operations without reliance on heavy machine learning frameworks.

---

## 🏗️ Clean System Architecture
The repository enforces clean file organization and separation of modules:

- `src/main_gui.py`: Central Tkinter desktop application coordinator and UI manager.
- `src/Pencil_Sketch.py`: Mathematical pixel-division pipeline for sketching algorithms.
- `src/color_mood.py`: 3D Tensor scaling matrices handling artistic balance shifts.
- `src/hybrid_image_generator.py`: Low-pass and High-pass frequency domain blending pipeline.
- `src/sharpening.py`: Interactive GUI module for real-time spatial domain high-boost filtering.
- `images/`: Local storage containing default input validation assets.
- `assets/`: Image store showcasing output results for visual confirmation.

---

## 🧮 Core Experiments & Mathematical Foundations

### 1. Color Dodge Pencil Sketching
This pipeline mimics traditional darkroom film processing techniques. The code transitions a direct-color asset into a grayscale matrix, inverts it, applies a Gaussian Low-Pass filter, and performs a native matrix element-wise division.

The math treats the blurred image as a dynamic illumination layer, scaling the contrast dynamically via:
$$\text{Sketch}(x,y) = \min\left(\frac{\text{Gray}(x,y) \times 255}{255 - \text{Blurred}(x,y) + \epsilon}, 255\right)$$
*(Where $\epsilon = 1e-5$ is injected to prevent illegal division-by-zero errors at pure white pixels).*

### 2. Multi-Mood Color Tensor Scaling
Instead of applying generic lookup filters, this engine slices the image array into separate spatial channels along the third axis (`axis=2`). It alters color profiles by applying distinct scalar weights directly to the 3D matrix tensors ($R, G, B$):

- **Warm Tone:** Scales Red and Green vectors while depressing Blue wavelengths:
  $$\begin{bmatrix} R' \\ G' \\ B' \end{bmatrix} = \begin{bmatrix} 1.20 & 0 & 0 \\ 0 & 1.10 & 0 \\ 0 & 0 & 0.90 \end{bmatrix} \begin{bmatrix} R \\ G \\ B \end{bmatrix}$$
- **Cool Tone:** Heavily amplifies the Blue channel coefficient by $1.25\times$.

### 3. Spatial Frequency Hybrid Synthesis
This project implements frequency isolation based on human visual perception limits. High spatial frequencies (sharp edges) dominate our sight from close distances, whereas low spatial frequencies (smooth shapes) dominate from afar.

- **Low-Pass Filter (LPF):** Isolates base shapes by applying a wide Gaussian distribution kernel ($\sigma=10$) to Image 1.
- **High-Pass Filter (HPF):** Subtracts low-frequency structures from the original details matrix of Image 2:
  $$I_{\text{high}} = I_{\text{original}} - G_{\sigma=5}(I_{\text{original}})$$
- **Linear Blending Matrix:** Synthesizes the final hybrid optical illusion using scalar weights:
  $$\text{Hybrid} = (0.4 \times I_{\text{low}}) + (0.6 \times I_{\text{high}})$$

### 4. High-Boost Spatial Sharpening
This module implements unsharp masking to amplify high-frequency details (edges) within an image, allowing for dynamic user manipulation.

- **Unsharp Mask Generation:** We first extract the high-frequency components by applying a Gaussian Blur (Low-Pass) and subtracting it from the original matrix:
  $$I_{\text{mask}}(x,y) = I_{\text{original}}(x,y) - G_{\sigma}(I_{\text{original}}(x,y))$$
- **High-Boost Filtering:** The mask is then multiplied by a user-defined scalar weight ($k$) and added back to the original image to enhance edge contrast:
  $$I_{\text{sharpened}}(x,y) = I_{\text{original}}(x,y) + k \cdot I_{\text{mask}}(x,y)$$
*(When $k > 1$, the process operates as a High-Boost filter, significantly amplifying structural textures).*

---

## 🖥️ Application Showcase

### 1. Interactive High-Boost Sharpening GUI
Provides an analytical testing environment featuring:
- **Side-by-side comparative rendering** (Original vs. Processed matrix).
- **Real-time execution** updating the visual matrix dynamically as the boost slider ($k$) is modified.

### 2. Pencil Sketch Pipeline
<p align="center">
  <img src="assets/pencil_sketch_output.png" width="380" alt="Pencil Sketch Final Output">
</p>

### 3. Frequency Blending Illusion
<p align="center">
  <img src="assets/hybrid_image_output.png" width="250" alt="High Frequency Detail Layer">
</p>

---

## 🚀 Execution Instructions

1. **Clone the project repository locally:**
   ```bash
   git clone [https://github.com/pranay-porwal-dev/classical-dip-toolkit.git](https://github.com/pranay-porwal-dev/classical-dip-toolkit.git)
   cd classical-dip-toolkit

   a. Install dependencies: pip install -r requirements.txt
   b. Launch a specific module:
        python src/main_gui.py
         # Or launch individual tools like:
        python src/sharpening.py