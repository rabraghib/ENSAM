# 🧠 Computer Vision - Ultimate Cheatsheet (Vision par Ordinateur)

**Course:** Pr. Adil CHERGUI - ENSAM Casablanca, Génie Informatique, 2024/2025
**Covers 100% of:** Ch.1 _Introduction à la vision par ordinateur_ · Ch.2 _Introduction à OpenCV_ · _Modèles de caractérisation des images_ · _TP 7 Filtres à convolution_ · _TP 8 Points d'intérêt et descripteurs_

**Legend**

- _Italics_ = the French term used in the course (the exam will use it).
- **📌** = standard knowledge **not written in the handouts**, added only because you need it to answer a TP question. Everything without 📌 comes from the course.
- **⚠** = a typo or inconsistency in the handouts; the cheatsheet tells you what is correct.
- **🧩** = memory aid (mnemonic or grouping) invented for this cheatsheet - a learning tool, not course content.
- Diagrams are Mermaid blocks (rendered by GitHub, Obsidian, VS Code with a Mermaid extension, Typora…). ASCII graphs render everywhere.

---

## 0. The whole course on one page

```mermaid
mindmap
  root((Computer Vision))
    Ch1 Foundations
      Definition and human vision
      CV vs AI ML DL
      Digital image
        Sampling = space
        Quantization = values
        Raster vs vector
        Gray 8 bits and RGB
        Definition vs resolution
      Applications
      9 difficulties
    Ch2 OpenCV
      History Intel Willow Garage Itseez Intel
      BSD license
      2500 plus algorithms
      Capabilities and ML
    Characterization
      Global vs local
      Histograms
      Texture statistical vs structural
      Contours edges corners
      Detectors
        Harris
        FAST
        SURF
        SIFT
      Evaluation criteria
    TP7 Filters
      Convolution
      Mean Gaussian Median Bilateral
      Noise and MSE
      Sobel Laplacian
      Canny
    TP8 Keypoints
      Harris and Shi-Tomasi
      FAST SIFT ORB SURF
      BFMatcher
      RANSAC and homography
```

**The single storyline that connects everything** (learn this and every chapter falls into place):

```mermaid
flowchart LR
    A["Real scene<br/>continuous analog signal"] --> B["Acquisition<br/>sensor"]
    B --> C["Sampling<br/>discretize space"]
    C --> D["Quantization<br/>discretize values"]
    D --> E["Digital image<br/>matrix of numbers"]
    E --> F["Filtering TP7<br/>remove noise"]
    F --> G["Derivatives<br/>Sobel Laplacian Canny"]
    G --> H["Interest points<br/>Harris FAST SIFT SURF ORB"]
    H --> I["Descriptors<br/>vectors"]
    I --> J["Matching<br/>BFMatcher L2 or Hamming"]
    J --> K["RANSAC<br/>reject outliers"]
    K --> L["Homography<br/>locate object"]
```

Why this order matters: a computer only sees numbers (E). Numbers are noisy → we smooth (F). Objects are defined by _changes_ of intensity → we differentiate (G). Changes in _all_ directions = corners = stable points (H). To compare points across images, we summarize their neighborhood (I), compare summaries (J), throw away wrong pairs (K), and compute the geometric transformation (L).

---

## 1. Chapter 1 - Foundations

```mermaid
mindmap
  root((Ch1))
    What is CV
      Interdisciplinary
      Understand images and videos
      Visual cortex in occipital lobe
    Relations
      AI overlaps Robotics and ML
      DL inside ML and CNN inside DL
      CV overlaps them all
    Digital image
      Function I of x y
      Sampling
      Quantization
      Raster pixels
      Vector primitives
    Encoding
      Gray 0 black 255 white
      12 14 16 bits
      Binarization 1 bit
      RGB 16.7 million colors
    Size
      Definition pixels
      Resolution dpi ppp
    Difficulties
      Camera
      Geometry
      Appearance
```

### 1.1 Definition & human vision

- **Computer vision** = "an **interdisciplinary** field that aims to allow computers to **understand what is seen in images and videos**."
- **Human vision**: the **visual cortex** (_cortex visuel_) is in the **occipital lobe** (_lobe occipital_). It is the **primary cortical region** that **receives, integrates and processes** visual information **relayed by the retinas**.

### 1.2 Is CV artificial intelligence? (the Venn diagram)

```
        ┌──────────── Artificial Intelligence ────────────┐
        │  "a programme which can sense, think, act        │
        │   and adapt"                                     │
   ┌────┼─────┐                          ┌────────────────┼────┐
   │ Robotics │                          │ Machine Learning    │
   │    │     │                          │  ┌ Deep Learning ┐  │
   └────┼─────┘                          │  │   ┌ CNN ┐     │  │
        │                                │  │   └─────┘     │  │
        │                                │  └───────────────┘  │
        │                                └────────────────┼────┘
        │      ┌──────── Computer Vision ────────┐         │
        └──────┼───── overlaps AI, Robotics, ────┼─────────┘
               │       ML and DL (partly)        │
               └─────────────────────────────────┘
 Robotics and ML overlap AI (drawn partly outside it) · DL ⊂ ML · CNN ⊂ DL · CV overlaps all
```

**Answer to "is CV AI?"** → **partly**. CV **intersects** AI/ML/DL/Robotics but is **not contained** in DL. Proof by example: **Canny or Harris = CV with zero learning**; a CNN classifying cats = CV ∩ DL.

**8 associated fields** (slide): Augmented Reality · Mathematics & Physics · Electrical Engineering · Artificial Intelligence · Machine Learning · Cognitive Science · Image Processing · Computer Graphics.
🧩 Group them: **Theory** (Math & Physics, Cognitive Science) · **Hardware** (Electrical Engineering) · **Intelligence** (AI, ML) · **Pixels** (Image Processing, Computer Graphics, AR).

### 1.3 Sampling (_échantillonnage_) - the course's exact idea

The visible world is a **continuous, analog signal**; we transform it into a **discretized, digital** format **by sampling**.

> Sampling is a **data-reduction operation** that keeps the content **carrying the most relevant information**. The sampled signal **resembles the initial signal with much less information**.

```
analog signal (continuous)            sampled signal (discrete)
   ▲      ___                            ▲      •
   │    _/   \_        _                 │    •   •        •
   │   /       \     _/ \                │   •     •     •   •
   │__/         \___/    \__             │ •         • •       •
   └──────────────────────────► x        └──────────────────────► x
                                          (only these values are kept)
```

### 1.4 How computers "see"

Only **matrices of numbers**. A color image = **3 matrices** (one per channel). A gray image = **1 matrix** (2D array).

```
 What you see:  a dark dot          What the computer sees:
                                      255 255 255
       ·                              255  20 255
                                      255 255 255
```

### 1.5 Acquisition (figure _L'acquisition de l'image_)

Eye: light → cornea, pupil, iris, lens (_cristallin_) → **retina** → optic nerve.
Camera sensor ("millions of light sensors"):

```mermaid
flowchart TB
    L["Incoming visible light"] --> IR["IR-blocking filter<br/>plus microlenses"]
    IR --> CF["Color filters<br/>choose which color reaches each sensor"]
    CF --> S["Color-blind sensors<br/>convert light into electricity"]
    S --> AN["Analog signal"]
    AN --> DG["Sampled digital signal"]
```

**Key idea:** the photosites are **color-blind**; color comes **only from the filters** above them.

### 1.6 The digital image = sampled + quantized

Mathematically an image is a **function I(x, y)** on a plane of **limited extent** (width × height). Its amplitude is a **level on a luminous scale** (monochrome) or a **color from a chromatic palette** (color).

|                           | **Sampling** (_échantillonnage_)                                                  | **Quantization** (_quantification_)                                           |
| ------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Discretizes               | **space** (x, y)                                                                  | **values** I(x, y)                                                            |
| Course definition         | associate to each (often rectangular) zone **R(x, y)** a **unique value I(x, y)** | **reduce the number of different values** I(x, y) can take                    |
| Loss type                 | values measured only at a **finite number of positions**                          | values limited to a **finite number of levels** (analog → digital conversion) |
| Visual effect when pushed | blocky / pixelated (256² → 32²)                                                   | banding / posterization (6 bits → 1 bit)                                      |
| Slide label               | "Résolution spatiale"                                                             | "Résolution tonale"                                                           |

> **Une image numérique est une image échantillonnée ET quantifiée.**

```
            SAMPLING ↓ fewer pixels                QUANTIZATION ↓ fewer levels
256×256 ██████  128×128 ▓▓▓▓  64×64 ▒▒  32×32 ░   6b → 4b → 3b → 2b → 1b
LARGE amount of information  ───────────────────────────────►  SMALL amount
```

### 1.7 Raster vs vector

|                | **Raster** (_matricielle_)                                   | **Vector** (_vectorielle_)                                                                                             |
| -------------- | ------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------- |
| Made of        | 2D (or more) **array of pixels** (_pixel = picture element_) | **geometric primitives**: segment, point, circle, polygon, **Bézier curve**… + attributes (color, position, thickness) |
| Produced by    | **acquisition systems**: microscope, camera, flatbed scanner | **mathematical formulas**                                                                                              |
| Zoom           | loses quality                                                | **infinite zoom without quality loss**                                                                                 |
| Course formats | .tif, .bmp, .png, .jpg                                       | .ps, .eps, .fig, .svg                                                                                                  |
| In this course | ✅ **used exclusively**                                      | ❌                                                                                                                     |

**Storage-formats slide** (memorize the one-liners):

| Raster (pixel-based, _resolution dependent_)         | Vector (curve-based, _resolution independent_) |
| ---------------------------------------------------- | ---------------------------------------------- |
| **JPG** web & print photos, quick previews           | **PDF** print files & web documents            |
| **GIF** animation & transparency, **limited colors** | **EPS** individual vector design elements      |
| **PNG** transparency, **millions of colors**         | **AI** original Adobe Illustrator files        |
| **TIFF** high-quality print graphics & scans         | **SVG** vector files for web publishing        |
| **RAW** unprocessed camera data                      |                                                |
| **PSD** layered Photoshop files                      |                                                |

🧩 Vector = "**PEAS**" → **P**DF, **E**PS, **A**I, **S**VG.

### 1.8 Bit depth - the 2ⁿ rule

**n bits → 2ⁿ levels, from 0 to 2ⁿ − 1.** Gray standard: **8 bits = 256 levels, 0 = black, 255 = white**.

| bits   | 1   | 2   | 3   | 4   | 6   | **8**   | **12**    | **14**     | **16**     |
| ------ | --- | --- | --- | --- | --- | ------- | --------- | ---------- | ---------- |
| levels | 2   | 4   | 8   | 16  | 64  | **256** | **4 096** | **16 384** | **65 536** |

12/14/16 bits: detect **subtler variations**, but visualization needs **adapted software**.

**Quantization** = coding the image on a **reduced number of bits** ("the right number") → **distortions + loss of information**.
Example 8 → 2 bits: q = ⌊v/64⌋ → {0,1,2,3}; display q×85 → {0, 85, 170, 255}; pixel 100 → 85 (error 15).

**Binarization** = **quantization on 1 bit**: 0 (black) / 1 (white). Purpose: objects become **easy to identify**. Afterwards often needed: **cleaning segmentation** (small **noise particles**) or extracting **shape** information.

**Color (RGB / _RVB_)**: 3 components per pixel, enough to represent **all colors including grays** (R = G = B → gray). 8 bits each → **256³ = 16 777 216 ≈ 16 million colors**.
⚠ OpenCV stores **BGR** → `[0, 0, 255]` = **red**; convert with `cv2.cvtColor(img, cv2.COLOR_BGR2RGB)` before `plt.imshow`.

### 1.9 Definition vs resolution (classic trap)

|         | **Definition** (_définition_)                                          | **Resolution** (_résolution_)                            |
| ------- | ---------------------------------------------------------------------- | -------------------------------------------------------- |
| Meaning | number of pixels **width × height** (columns × rows), "size in pixels" | number of pixels **per unit of length**                  |
| Unit    | pixels                                                                 | **ppp** (points per inch) = **dpi**, sometimes points/cm |
| Example | **1600×1200**                                                          | 300 dpi                                                  |

**Formulas you will need**

- print size (inches) = pixels ÷ dpi → 2400×1800 at 300 dpi = **8 × 6 in**.
- memory (bytes) = W × H × channels × bits ÷ 8 → 1600×1200 gray 8-bit = **1 920 000 B**; RGB = **5 760 000 B**; binary = **240 000 B**.

### 1.10 Applications

- "You may know them": **Snapchat/Instagram filters, OCR, license-plate reading, self-driving cars, sports analysis, facial recognition**.
- "Much more": **image recognition, object detection, segmentation, AI art, image similarity, deep fakes, body-pose detection, image generation**. "Applications are infinite!"

### 1.11 The 9 difficulties - learn them in 3 families 🧩

```mermaid
mindmap
  root((Why CV is hard))
    Camera
      Acquisition limits of camera and sensor
    Geometry
      Viewpoint variation
      Scale change
      Non-rigid deformation
      Occlusion
    Appearance
      Illumination variation
      Clutter le desordre
      Intra-class variation
      Ambiguous optical illusions
```

| Difficulty (_French_)                                       | Course illustration                                            |
| ----------------------------------------------------------- | -------------------------------------------------------------- |
| Acquisition limits (_limitations de l'acquisition_)         | noisy night photo of the Louvre + pixelated zoom               |
| Viewpoint (_variation du point de vue / angle de prise_)    | same object, different angles                                  |
| Illumination (_variation de la luminosité_)                 | -                                                              |
| Scale (_changement d'échelle_)                              | giant vs small man with laptops; Hassan II mosque near/far     |
| Non-rigid deformation (_déformations non-rigides_)          | -                                                              |
| Occlusion (_l'occlusion_)                                   | object partly hidden                                           |
| Clutter (_le désordre_)                                     | **camouflaged octopus on coral**, crowded street full of signs |
| Intra-class variation (_variation des classes d'objets_)    | **many very different beds**                                   |
| Ambiguous optical illusions (_illusions optiques ambiguës_) | -                                                              |

**Why it matters later:** SIFT/SURF exist precisely to be **invariant** to scale, rotation, illumination and small viewpoint changes.

---

## 2. Chapter 2 - OpenCV

### 2.1 Tools & why Python

Languages to do CV: **Matlab**, **C++ and Java**, **Python**.
Python because: **easy to learn & accessible**, **language of AI**, **best & easiest libraries** such as **OpenCV for classical CV**.

### 2.2 History (exact facts - highly quizzable)

```mermaid
flowchart LR
    I1["Intel<br/>initial developer"] --> W["Willow Garage<br/>support since 2008<br/>robotics company"]
    W --> IT["Itseez<br/>takes over support"]
    IT --> I2["Intel<br/>2016 buys Itseez<br/>support back to Intel"]
    N["NVidia<br/>Sept 2010 announces CUDA functions"] -.-> W
    I2 --> V["OpenCV 4.8.0<br/>2 July 2023<br/>current version per slide"]
```

| Fact        | Value                                                                                                                                                                                                                                                                                                                   |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Name        | **Open Computer Vision**                                                                                                                                                                                                                                                                                                |
| What        | **free graphics library** specialized in **real-time image processing**                                                                                                                                                                                                                                                 |
| License     | **BSD**                                                                                                                                                                                                                                                                                                                 |
| Size        | **> 2500 optimized algorithms** (slide 6) - ⚠ slide 8 says "**at least 2700**"                                                                                                                                                                                                                                         |
| Community   | **> 60 000 users**, **> 36 million downloads**                                                                                                                                                                                                                                                                          |
| Users       | Google, Yahoo, Microsoft, Intel, IBM, Sony, Honda, Toyota; startups Applied Minds, VideoSurf, Zeitera                                                                                                                                                                                                                   |
| Deployments | Street View stitching · intrusion detection · mining equipment monitoring in **China** · robots at **Willow Garage** · drowning detection in pools in **Europe** · interactive art in **Spain & New York** · runway debris checks in **Turkey** · product-label inspection worldwide · fast face detection in **Japan** |

### 2.3 Capabilities (lists from the slides)

```mermaid
mindmap
  root((OpenCV))
    Classical processing
      Read write display image and video
      Gray and color histograms
      Smoothing filtering
      Thresholding Otsu adaptive
      Segmentation connected components GrabCut
      Mathematical morphology
      Hough lines segments circles
      Viola Jones faces
      Boosted classifier cascades
      Motion detection and history
      Mean-shift and Camshift tracking
      Interest point detection
      Lucas Kanade optical flow
      Delaunay Voronoi convex hull
      Least squares ellipse fitting
    Machine learning
      K-means
      AdaBoost boosting
      Neural networks
      SVM separateur a vaste marge
      Statistical estimator
      Decision trees random forests
      Cascades or neural network classification
```

**High-level overview (16):** image manipulation · segmentation · feature extraction · **Haar Cascade** object detection · image analysis & transformations · background removal · tracking (optical flow, MeanShift) · face swap · OCR & text detection · QR & barcode reading · **YOLOv3 and SSD** · neural style transfer · colorizing B&W photos · computational photography (noise removal, inpainting) · facial recognition · video & video streams.
Reference: **https://docs.opencv.org**.

---

## 3. Image characterization (_Modèles de caractérisation_)

### 3.1 The taxonomy

```mermaid
flowchart TB
    C["Characterization<br/>measurable properties to compare images"] --> DS["Domain-specific<br/>faces, fingerprints, conceptual<br/>synthesis of low-level features"]
    C --> G["General<br/>color, texture, shape<br/>application-independent"]
    G --> GL["Global<br/>whole image or regular zones<br/>histograms, Fourier spectra, textures"]
    G --> LO["Local<br/>after segmentation or edge detection<br/>edges, corners, interest points, ROIs"]
```

**Abstraction trade-off** (memorize the direction):

```
LOW level  (acts on pixels)   →  EASY to localize   ·  HARD to understand meaning
HIGH level (built on low)     →  HARD to localize   ·  EASY to understand meaning
```

**Why reduce the representation space** for local similarity: ① **less computation time**, ② **more robustness**.

Families of methods: **statistical** (histograms) · **texture** (granularity, uniformity, repetitiveness) · **geometric primitives** (blobs, ROIs, edges, corners, interest points - the _geometric distribution_ of primitives).

### 3.2 Histograms

- **Most used statistical tool**; estimates the distribution through the **probability density**; range of values split into **classes (bins)**, each with a **count**.
- **Gray histogram**: number of pixels per gray level; **8-bit → 256 bins**; **Σ bins = number of pixels**.
- **Simplified**: fewer bins. **Normalized**: Σ bins = **1** → each bin = **% of pixels**.
- **Color**: RGB best for visual systems (3D components have **better discriminating power** than gray). Two constructions: **one histogram per channel** (efficiency questioned) or a **color histogram** on the color spectrum (one bin = one color or set of colors, depending on quantization).
- **Local histogram**: on **part of the image** (any shape) or **around a point**.
- ⚡ Big limitation (explain it if asked): a histogram **ignores where pixels are** → two different images can have the same histogram → motivates **local** features.

```
count
 ▲        ██
 │        ██            ██
 │   ██   ██   ██       ██
 │   ██   ██   ██  ██   ██
 └──────────────────────────► gray level 0 … 255
   Σ heights = W × H   (normalized: Σ = 1)
```

### 3.3 Texture

Definition: **"spatial repetition of the same pattern in different directions of space"**; describes **homogeneous aspects of surfaces**. Adjectives: **coarse, fine, smooth, speckled, granular, marbled, regular, irregular**.

|            | **Statistical**                                                                                                                                                                                                                                                                                                       | **Structural**                                                                                                     |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| View       | texture = realization of a **stationary stochastic process**; parameters **per pixel**                                                                                                                                                                                                                                | **structural + contextual** info of **primitive shapes**                                                           |
| Best for   | fine/random textures                                                                                                                                                                                                                                                                                                  | **macroscopic** textures                                                                                           |
| Methods    | _direct_: **co-occurrence matrices**, run-length matrices (_longueurs de plages_), neighborhood matrix, auto-correlation, **Markov**, autoregressive, mathematical morphology · _transformed plane_: spectral density, local extrema, **Fourier**, **Karhunen–Loève**, **Walsh–Hadamard**, **Slant**, digital filters | steps: ① identify **constituent elements** ② define **placement rules** · structures: **graphs** and **syntactic** |
| 🧩 Example | sand                                                                                                                                                                                                                                                                                                                  | brick wall                                                                                                         |

### 3.4 From regions to corners

Interest points (= **characteristic points = keypoints**) are used for **object recognition, 3D reconstruction, visual tracking, image-database indexing, content-based retrieval**. Idea: study **a few special points** chosen by **local analysis**, numerous enough and **stable** under usual perturbations.

Two ways to find relevant zones: **region approach** (homogeneous colors) vs **contour approach** (discontinuities) → interest points are a **special case of the contour approach**.

**Contour = variation**, detected in 2 ways:

```
 Signal I(x)              1st derivative I'(x)          2nd derivative I''(x)
      ┌──── high              ▲   peak  ← MAX of           ▲  +
      │                       │   /\      gradient         │  /\
 ─────┘ low              ─────┴──/  \─────           ──────┴─/  \  ┌──────
   edge here                                                    \/ ← ZERO-CROSSING
                                                                   of the Laplacian
 "steep transition slope"  → local MAXIMA of gradient   "change of concavity" → ZERO-CROSSINGS of Laplacian
```

Numeric: `10 10 10 50 90 90 90` → I' = `0 0 40 40 0 0` (max at the edge) → I'' = `0 40 0 −40 0` (sign change = zero-crossing at value 50).

**Edge vs corner**: an **edge** (_arête_) = **a straight line separating two half-planes**; a **corner** = where the contour changes direction (Fig. 1.4: edges marked by lines, corner by a cross; Fig. 1.5: first 3×3 pattern = corner, others = edges).
Why corners: **close to visual estimation** + **few in number**. Weakness: **occlusion, shadows, noise** can break correspondences.
All four detectors (Harris, FAST, SURF, SIFT) start from **the notion of a corner**.

### 3.5 Harris & Stephens - complete logic

```mermaid
flowchart TB
    A["Gray image<br/>or color R G B"] --> B["Smooth: Gaussian S sigma<br/>sigma = 1.5 removes noise points"]
    B --> C["Derivatives Ix Iy<br/>Sobel = 1 2 1 smoothing times -1 0 1 derivative"]
    C --> D["Matrix M over window W<br/>sum Ix2, sum IxIy, sum Iy2"]
    D --> E["Score H = det M - k trace M squared<br/>k = 0.04"]
    E --> F["Keep local extrema only<br/>non-extrema suppression"]
    F --> G["Threshold on H<br/>drop weak unstable points"]
    G --> H["Interest points<br/>plus 8-component color descriptor"]
```

**Where M comes from** (understand, don't just memorize):

1. Moravec-style **auto-correlation**: C(x,y) = Σ_W [I(xᵢ,yᵢ) − I(xᵢ+Δx, yᵢ+Δy)]² = "how much does the window change if I shift it by (Δx, Δy)?"
2. **1st-order Taylor**: I(xᵢ+Δx, yᵢ+Δy) ≈ I(xᵢ,yᵢ) + [Iₓ, I_y]·[Δx, Δy]ᵀ
3. Substitute: C = [Δx Δy] · **M** · [Δx Δy]ᵀ with **M = [[ΣIₓ², ΣIₓI_y], [ΣIₓI_y, ΣI_y²]]**
   ⚠ Doc eq. (1.1)/(1.2) swap indices "I(yᵢ+Δx, xᵢ+Δy)"; correct form is I(xᵢ+Δx, yᵢ+Δy).

**Eigenvalues α, β of M decide everything** (Fig. 1.6):

```
 β (2nd eigenvalue)
 ▲
 │  EDGE      │   CORNER
 │  β ≫ α     │   both large → change in ALL directions
 │            │
 ├────────────┼──────────────────
 │  UNIFORM   │   EDGE
 │  both      │   α ≫ β → change in ONE direction
 │  small     │
 └────────────┴──────────────────► α (1st eigenvalue)
```

**Score** H = det(M) − k·trace(M)² = **αβ − k(α+β)²** (no need to compute eigenvalues).

| Case   | α, β     | H (k = 0.04)         | Sign    |
| ------ | -------- | -------------------- | ------- |
| corner | 10, 10   | 100 − 16 = **84**    | large + |
| edge   | 10, 0.1  | 1 − 4.08 = **−3.08** | −       |
| flat   | 0.1, 0.1 | **0.0084**           | ≈ 0     |

**Color version**: M = [[S_σ(Rₓ²+Gₓ²+Bₓ²), S_σ(RₓR_y+GₓG_y+BₓB_y)], [same, S_σ(R_y²+G_y²+B_y²)]], S_σ = Gaussian smoothing.

**The 5 implementation factors** (the method's "intrinsic problem" = too much freedom; set by programming & experimentation):
🧩 **"Every Detector Keeps Some Filters"** → **E**xtrema (local) · **D**erivatives · **K** · **S**euillage (threshold on H) · **F**ilters against noise.

| Factor           | What the course says                                                                                                                                                                                                                                                                        |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ① Local extrema  | detection gives **adjacent points** → keep a pixel only if H is a **max or min** in its neighborhood                                                                                                                                                                                        |
| ② Derivatives    | 2nd order: accent **polarity change** but **sensitive to rotation**; 1st order: gradient masks → **Sobel** (directional, popular): **[1 2 1] ∗ [−1 0 1]** (⚠ doc prints "[−1 0 −1]": typo). Per channel: Iₓ² = Σ(dₓI)², I_y² = Σ(d_yI)², IₓI_y = Σ dₓI·d_yI. 3×3 most common               |
| ③ k              | interpretation **difficult**; Fig. 1.7 (1024×768): k = 0.01→**230**, 0.02→**600**, 0.03→**966**, 0.04→**2965**, 0.05→**>15 000**; changing k **changes the nature** of points; **k = 0.04** retained (points are visually corners, satisfying number, adapted density); TP 8: **0.04–0.06** |
| ④ Threshold on H | removes **low-response** points, **less stable** under changes of acquisition conditions                                                                                                                                                                                                    |
| ⑤ Noise filters  | without smoothing, **noise pixels become interest points**; Gaussian **σ = 1.5** (= half the derivative filter size), chosen experimentally                                                                                                                                                 |

```
Fig 1.7 - points detected vs k (course experiment)
k=0.01 │▏ 230
k=0.02 │▍ 600
k=0.03 │▋ 966
k=0.04 │██ 2965        ← retained value
k=0.05 │██████████ >15000 (image flooded with points)
```

📌 In the textbook formula with a fixed threshold, larger k lowers H; the course's figure shows the opposite trend for their implementation. **On the exam, state the course's conclusions** (experimental choice, k = 0.04, k changes the nature of points).

**Large derivative mask** rules (contradictory → compromise; real scenes need several sizes; **no formal theory** to mix masks, only "**recipes**"):

| Large mask           |                         |
| -------------------- | ----------------------- |
| noise sensitivity    | ↓ **less sensitive** ✔ |
| computation time     | ↑ **higher** ✘          |
| contour localization | ↓ **worse** ✘           |

**Harris color descriptor** (8 components): **v = (R, ‖∇R‖², V, ‖∇V‖², B, ‖∇B‖², ∇R·∇V, ∇R·∇B)**. Why good: uses **only 1st-order derivatives** → avoids the **noise & rotation sensitivity** of 2nd/3rd-order differential invariants; **most compact** (all photometric info in 8 numbers → quality vs storage/computation cost).

### 3.6 FAST - Features from Accelerated Segment Test

**Motivation**: Harris needs **derivatives = costly**, and detection is only the **first step** → FAST decides with **a few pixel comparisons**.

```
            16  1  2
         15          3          Circle of radius 3 = 16 pixels around P.
       14              4        Corner if an ARC of CONTIGUOUS pixels, all
       13      P       5        different from P (brighter or darker),
       12              6        is LONGER THAN 3/4 of the perimeter.
         11          7          Fig 1.8: arc of 15 out of 16 → corner.
            10  9  8
   Quick test first: pixels 1, 5, 9, 13 (90° apart)
   → if they fail, REJECT immediately: rejection costs 1/4 of the comparisons (4 instead of 16)
```

- **Radius** is in principle a parameter; **3 pixels** works well in practice.
- 📌 Why 4 points suffice: an arc of 12 contiguous among 16 always contains **≥ 3 of {1, 5, 9, 13}**; if 2+ fail → impossible.
- **Non-max suppression** needs a **corner strength** (_ténacité_), e.g. **Σ |center − arc pixels|**.
- Use when **speed** matters: **visual tracking in video**.
- **No descriptor proposed** by the authors (left to the task): borrow another method's vectors, or use **graph-based structural** approaches (light color info + **neighborhood relations** between points).

Worked: P = 100, t = 20 → "different" means > 120 or < 80. Pixels 1,5,9,13 = 150,160,155,98 → 3 pass → full test; 14 contiguous > 120 → 14/16 > 3/4 → **corner**.

### 3.7 SURF - Speeded Up Robust Features

**Problem solved: scale.** Same object at different distances → different sizes → same-size neighborhoods don't match → attach a **scale factor to each point** (**scale invariance**), and stay **fast**.

```mermaid
flowchart LR
    A["Image"] --> B["Approximated Hessian<br/>filters Dxx Dyy Dxy"]
    B --> C["det H approx<br/>= Dxx Dyy - 0.9 Dxy squared"]
    C --> D["High curvature<br/>variation in more than 1 direction"]
    D --> E["Local max in space AND scale<br/>H of x y sigma, above min det"]
    E --> F["Descriptor<br/>Haar wavelets 4x4x4 = 64"]
```

- Hessian at scale σ: H(P,σ) = [[Lₓₓ, Lₓᵧ], [Lₓᵧ, Lᵧᵧ]], **Lₓₓ = image ∗ ∂²g(σ)/∂x²** (2nd-order Gaussian derivatives), approximated by **Dₓₓ, Dₓᵧ, Dᵧᵧ**.
- **det(H_approx) = DₓₓDᵧᵧ − (0.9·Dₓᵧ)²** = the "**Hessian**", the **single measure** for **location and scale**; measures **curvature intensity**.
- 2nd order → computable with **Laplacian-of-Gaussian** at several σ → **H(x, y, σ)** (3 variables).
- Example: Dₓₓ=5, Dᵧᵧ=4, Dₓᵧ=2 → 20 − 3.24 = **16.76**.

**Descriptor - derive the 64:**

```
 point at scale s ─► oriented square 20s × 20s ─► Haar responses dx, dy (size 2s),
 weighted by Gaussian σ₁ = 3.3s ─► split 4 × 4 sub-regions ─► per cell (Σdx, Σdy, Σ|dx|, Σ|dy|)
 ─► 4 × 4 × 4 = 64
```

Why |dx|, |dy|: carry **polarity** information. Fig. 1.9:

| cell content             | Σdx            | Σ\|dx\|  | Σdy | Σ\|dy\| |
| ------------------------ | -------------- | -------- | --- | ------- |
| homogeneous              | low            | low      | low | low     |
| stripes along x          | low (± cancel) | **high** | low | low     |
| gradual increase along x | **high**       | **high** | low | low     |

⚠ text says "|dx| and |dy| strong" for the ramp; its figure shows **Σdx and Σ|dx|** - trust the figure.
📌 OpenCV SURF: descriptors **64 or 128**, modes **Upright / Normal**.

### 3.8 SIFT - Scale Invariant Feature Transform (David Lowe)

Goal: invariance to **noise, rotation, scale, illumination, minor viewpoint changes**.

```mermaid
flowchart TB
    A["Image I"] --> B["Gaussian scale space<br/>L = g sigma conv I<br/>sigma sampled in log steps"]
    B --> C["DoG = L of k sigma - L of sigma<br/>cheap replacement of costly LoG"]
    C --> D["Extrema vs 26 neighbors<br/>8 same scale + 9 above + 9 below"]
    D --> E["Filter: remove low contrast<br/>remove edge points via Hessian on DoG or Harris-like"]
    E --> F["Gradient m and theta in window<br/>Gaussian weight sigma = half window"]
    F --> G["8-bin orientation histograms<br/>4x4 cells from 16x16 window"]
    G --> H["Descriptor 4x4x8 = 128"]
```

- g*σ = (1/2πσ²)·e^(−(x²+y²)/2σ²); \*\*L(x,y,σ) = g*σ ∗ I(x,y)**; **DoG = L(x,y,kσ) − L(x,y,σ)\*\*.
- Fig 1.10: σₙ = 0.5, σ₀ = 1.6·2^(1/S), σ(o,s) = σ₀·2^(o+s/S), S = 3, O = 3, s_min = −1, s_max = S+2, o_min = 0.

```
   scale above   ░ ░ ░         9 neighbors
   current scale ░ ● ░   →     8 neighbors   (● = tested pixel)
   scale below   ░ ░ ░         9 neighbors
                               ─────────────
                               26 comparisons → extremum if min or max of all
```

- **m(x,y) = √[(I(x+1,y) − I(x−1,y))² + (I(x,y+1) − I(x,y−1))²]**
- **θ(x,y) = tan⁻¹[(I(x,y+1) − I(x,y−1)) / (I(x+1,y) − I(x−1,y))]**
- Gaussian weighting (σ = **half the window**, σ = 4 for 8×8): ① avoids **abrupt descriptor changes** when the window shifts slightly, ② **less weight to far gradients**.
- Figure example: 8×8 → **2×2** cells (simplified). Real: **16×16 → 4×4 cells × 8 orientations = 128**.
- Worked: dx = 40, dy = 30 → m = **50**, θ ≈ **36.9°** → votes in bin 0–45°.

### 3.9 The four detectors side by side

|                 | Harris                    | FAST                             | SURF                     | SIFT                        |
| --------------- | ------------------------- | -------------------------------- | ------------------------ | --------------------------- |
| Core idea       | auto-correlation matrix M | contiguous arc on a 16-px circle | Hessian determinant      | DoG extrema in scale space  |
| Derivatives     | 1st order                 | **none**                         | 2nd order (approximated) | DoG (≈ LoG, 2nd order)      |
| Scale invariant | 📌 no                     | 📌 no                            | **yes**                  | **yes**                     |
| Speed           | costly                    | **fastest**                      | fast ("speeded up")      | costlier                    |
| Descriptor      | 8 (color, course)         | **none**                         | **64** (Haar)            | **128** (orientation hist.) |
| Key numbers     | k = 0.04, σ = 1.5         | r = 3, 16 px, > 3/4, 1-5-9-13    | 0.9, 20s, 2s, 3.3s       | 26 neighbors, 4×4×8         |

### 3.10 Evaluation criteria

Modern trend: evaluate **detection** and **description** **separately**.

```mermaid
mindmap
  root((Evaluation))
    Matching quality
      Recall = correct over to-find
      Precision = correct over made
      depends on descriptor and matching strategy
    Detector
      Repeatability rate
        percent of points repeated
        robust if high under strong transformation
    Descriptor
      Information content
        cells of fixed size
        probability then entropy
    Several detectors
      Complementarity
        object recognition context
        ideally one detector per class
```

```
            to be found (50)                 made by the system (40)
        ┌─────────────────────┐        ┌───────────────────┐
        │        ┌────────────┼────────┼──┐                │
        │        │ CORRECT 30 │        │  │                │
        │        └────────────┼────────┼──┘                │
        └─────────────────────┘        └───────────────────┘
   Recall    = correct / to find = 30/50 = 0.60   ("did I find them all?")
   Precision = correct / made    = 30/40 = 0.75   ("are my matches right?")
```

**Repeatability**: 200 points, 150 found again after rotation → **75 %**.

---

## 4. TP 7 - Convolution filters

Objective: understand filtering and use it to **prepare an image** for processing such as **edge detection**. Skills: convolution, build/use a kernel, tune kernel parameters, analyze the effect on details, compare algorithms.

### 4.1 Convolution in one picture

```
   input neighborhood          kernel (weights)           output pixel
   ┌────┬────┬────┐          ┌─────┬─────┬─────┐
   │ 10 │ 10 │ 10 │          │ 1/9 │ 1/9 │ 1/9 │
   ├────┼────┼────┤    ⊗     ├─────┼─────┼─────┤   =   (8×10 + 100)/9 = 20
   │ 10 │100 │ 10 │          │ 1/9 │ 1/9 │ 1/9 │
   ├────┼────┼────┤          ├─────┼─────┼─────┤
   │ 10 │ 10 │ 10 │          │ 1/9 │ 1/9 │ 1/9 │
   └────┴────┴────┘          └─────┴─────┴─────┘
   slide the kernel over every pixel; output = weighted sum of the neighborhood
```

**Two golden rules about kernel weights** (they explain half the TP):

- **Σ weights = 1** → **smoothing/sharpening** kernels: a uniform zone keeps its value (mean, Gaussian, sharpen `[0 −1 0; −1 5 −1; 0 −1 0]`).
- **Σ weights = 0** → **derivative** kernels: a uniform zone gives **0**, only changes respond (Sobel, Laplacian).

📌 `filter2D` actually computes correlation (no kernel flip) - identical for symmetric kernels.

### 4.2 The filters

**Mean** (_moyenneur_) - K = (1/9)·ones(3×3). Each pixel → **mean of its neighbors**. **Bigger kernel → more smoothing → more detail lost** (TP sizes 3, 5, 8, 12, 15).

```python
cv2.blur(image, (3, 3))                 # box filter; even sizes like (8,8) accepted
kernel = np.ones((3, 3), np.float32) / 9
cv2.filter2D(image, -1, kernel)         # -1 = output depth = input depth
```

**Gaussian** - weights **decrease with distance** from the center:

```
3×3: 1/16 ·│1 2 1│     5×5: 1/273 ·│1  4  7  4 1│     7×7: 1/1003, center row
           │2 4 2│                 │4 16 26 16 4│          2 22 97 159 97 22 2
           │1 2 1│                 │7 26 41 26 7│          (corners 0)
                                   │4 16 26 16 4│
                                   │1  4  7  4 1│
```

```python
cv2.GaussianBlur(image, (7, 7), 0)      # ksize odd; sigma = 0 → computed from ksize
cv2.GaussianBlur(image, (9, 9), 5)      # sigma experiment: 1, 5, 10
```

📌 σ when 0: σ = 0.3·((ksize − 1)·0.5 − 1) + 0.8 (ksize 3 → 0.8; 5 → 1.1).

```
 Kernel weight profiles (1D slice through the center)

 Gaussian, small σ        Gaussian, large σ        Mean (box)
       █
       █                       ▄▄▄
      ███                    ▄█████▄               █████████
     █████                 ▄█████████▄             █████████
  ──────────►            ─────────────►            ─────────►
  sharp peak             wide bell                 flat: all weights equal
  = mild blur            = strong blur             = no preference for the center
```

TP answers: **↑σ → stronger blur** (in a fixed 9×9, very large σ ≈ mean 9×9) · **Gaussian before Canny** because derivatives **amplify noise** → false edges · **vs mean**: weighted (center counts most) vs equal weights → smoother, fewer artifacts, structure better kept, plus σ to tune.

**Median** (_médian_) - **non-linear**: pixel → **median** of the neighborhood → **ignores extreme values** → best for **impulse / salt-and-pepper** noise. `cv2.medianBlur(gray, 5)`.

**Bilateral** - `cv2.bilateralFilter(gray, 9, 75, 75)`. 📌 d = 9 (diameter), sigmaColor = 75, sigmaSpace = 75: weight = spatial closeness × intensity similarity → **smooths while preserving edges**.

**Why linear filters fail on salt noise - one patch, three filters:**

```
 10  12  11
 13 [255] 12      mean     = 346/9  ≈ 38.4   (outlier smeared)
 11  10  12       Gaussian = 1158/16 ≈ 72.4  (center weight 4/16 → even worse)
                  median   = sorted 10 10 11 11 [12] 12 12 13 255 → 12  ✔ outlier gone
```

### 4.3 Which filter for which noise? (decision graph)

```mermaid
flowchart TB
    Q["What noise?"] --> SP["Salt and pepper<br/>impulse: isolated 0 and 255"]
    Q --> GA["Gaussian or uniform<br/>small variations everywhere"]
    Q --> ED["Must keep edges sharp"]
    SP --> M["Median filter<br/>non-linear, ignores extremes"]
    GA --> G["Gaussian filter<br/>or mean, mild"]
    ED --> B["Bilateral filter<br/>spatial x intensity weights"]
    G --> CN["Before Canny: always Gaussian blur"]
```

### 4.4 Noise generators (bruit.py)

| Noise         | Code idea                                                                                               | Default params        |
| ------------- | ------------------------------------------------------------------------------------------------------- | --------------------- |
| Gaussian      | `np.random.normal(moyenne, sigma, image.shape)` added in **float32** → `np.clip(0,255)` → `uint8`       | mean 0, **σ = 25**    |
| Salt & pepper | `nombre_pixels = int(proportion·H·W)`; **half → 255 (salt)**, **half → 0 (pepper)** at random positions | **proportion = 0.05** |
| Uniform       | `np.random.uniform(-30, 30, image.shape)` added → clip → uint8                                          | **min −30, max 30**   |

Why **float32 + clip**: in uint8, 250 + 20 **wraps around** to 14; in float it's 270 → clipped to 255.
Example: 200×100 at 5 % → 1000 noisy pixels → **500 salt + 500 pepper**.

### 4.5 MSE (exo4.py)

**MSE = (1/N) Σ (I₁ − I₂)²** - `np.mean((img1.astype(float) - img2.astype(float)) ** 2)` (float avoids uint8 overflow).

```
 TP results (gray image_bruitee_2, 5×5 filters, bilateral 9/75/75)
 bilateral │███████████████████████████ 260.14  ← lowest
 Gaussian  │███████████████████████████ 261.75
 mean      │█████████████████████████████████ 322.10
 median    │██████████████████████████████████ 332.20
```

**"Lower MSE = visually better?" → NO**: a numeric metric must be **interpreted according to the goal** of the processing. Extra arguments: MSE ignores human perception; here it compares the filter's output to the **already-noisy input** → it measures **how much the filter changed the image**, not restoration quality (doing nothing → MSE 0).

### 4.6 Derivatives: Sobel & Laplacian

```
Gx = │-1  0 +1│      Gy = │+1 +2 +1│      G = √(Gx² + Gy²)
     │-2  0 +2│           │ 0  0  0│
     │-1  0 +1│           │-1 -2 -1│
 Gx reacts to horizontal change → VERTICAL edges · Gy → HORIZONTAL edges
```

Worked: patch `[10 10 200]×3 rows` → Gx = 190 + 380 + 190 = **760**, Gy = **0**, G = **760**. Flat patch → 0.

```python
sobel_x = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=3)   # dx=1, dy=0
sobel_y = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=3)   # dx=0, dy=1
magnitude = cv2.magnitude(sobel_x.astype(np.float32), sobel_y.astype(np.float32))
sobel_x = cv2.convertScaleAbs(sobel_x)                  # |x| → 8-bit for display
```

- **CV_64F**: derivatives are **negative** for bright→dark transitions; uint8 would clip them to 0 and **lose half the edges**.
- ⚠ Handout bug: `sobel_y = cv2.convertScaleAbs(magnitude)` → the "Sobel Y" plot shows the magnitude; should be `convertScaleAbs(sobel_y)`.
- ⚠ Handout copy-paste: Sobel text says "replace by the mean of neighbors" - wrong, Sobel is a **derivative** (Σ = 0).

**Laplacian** = **2nd derivative** → detects **rapid intensity variations**, used for **sharpening**.

```python
laplacian = cv2.Laplacian(image, cv2.CV_64F); cv2.convertScaleAbs(laplacian)
kernel = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]]); cv2.filter2D(image, -1, kernel)
```

📌 Sharpen kernel = identity − Laplacian `[0 1 0; 1 −4 1; 0 1 0]`, Σ = 1 → flat 50 stays 50; center 100 among 50s → 5·100 − 4·50 = 300 → **saturated 255**.
TP answers: **smooth before** (LoG idea) · **noise-sensitive** because a 2nd derivative amplifies high frequencies even more than the gradient.

```
 Noise amplification ladder (why we smooth first)
 original signal ── smoothing ↓noise ── 1st derivative ↑noise ── 2nd derivative ↑↑noise
```

### 4.7 Canny - 5 steps 🧩 "**S**ome **G**ood **T**eachers **T**est **T**wice"

```mermaid
flowchart LR
    S1["1 Noise reduction<br/>Gaussian blur<br/>example kernel 1/159"] --> S2["2 Gradient<br/>light to dark transitions"]
    S2 --> S3["3 Non-maximum suppression<br/>THIN lines, keep most intense"]
    S3 --> S4["4 Double threshold<br/>low and high"]
    S4 --> S5["5 Hysteresis<br/>keep weak pixels only if connected to strong"]
```

(Smoothing · Gradient · Thinning · Two thresholds · Tracking by hysteresis)

```
 gradient
 magnitude ▲
           │  ████  STRONG → always an edge
   high ───┼───────────────────────────────
           │  ▒▒▒▒  WEAK → kept ONLY if touching a strong edge (hysteresis)
   low  ───┼───────────────────────────────
           │  ░░░░  rejected
           └──────────────────────────────►
 cv2.Canny(blur, low, high) · TP pairs: 50-150, 100-200, 150-250 (blur 5×5)
```

Example kernel h = (1/159)·`[2 4 5 4 2; 4 9 12 9 4; 5 12 15 12 5; 4 9 12 9 4; 2 4 5 4 2]`.

- thresholds **too low** → noise & texture become edges (cluttered)
- thresholds **too high** → real edges missed, contours **broken**
- **blur first** → fewer false edges (gradient amplifies noise)

**Mini-project pipeline**: Image → Grayscale → Noise reduction → Filtering → Gradient → Canny → Contours; user chooses **filter, kernel size, Canny thresholds** with an **interactive OpenCV interface**; test **Gaussian+Canny, Median+Canny, Bilateral+Canny**. 📌 trackbars: `cv2.namedWindow`, `cv2.createTrackbar`, `cv2.getTrackbarPos`.

---

## 5. TP 8 - Interest points & descriptors

### 5.1 What is a keypoint? (exo1)

> A **particularly informative region**: **corner, texture, intersection of contours**…

```
  UNIFORM                    EDGE                       CORNER
 ┌─────────┐              ┌────┃────┐               ┌─────────┐
 │         │  shift →     │    ┃    │  shift ↕      │    ┏━━━━│  any shift
 │  [ ]    │  same        │   [┃]   │  same!        │   [┃ ]  │  → change
 │         │  content     │    ┃    │  shift ↔      │    ┃    │  in ALL
 └─────────┘  everywhere  └────┃────┘  changes      └────┃────┘  directions
  no info                  ambiguous along the edge   uniquely localized
  (λ small, small)         (λ large, small)           (λ large, large)
  information:  UNIFORM  <  EDGE  <  CORNER
```

Synthetic image: `np.zeros((500,500), uint8)`; rectangle (100,100)–(400,400), line y = 250 from x = 100 to 400, circle center (250,250) r = 50; color 255, thickness 3. Good keypoints = the square's corners and T-junctions.

### 5.2 Harris in OpenCV (exo2)

```python
gray = np.float32(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY))
corners = cv2.cornerHarris(gray, blockSize=2, ksize=3, k=0.04)
corners = cv2.dilate(corners, None)
result[corners > 0.01 * corners.max()] = [0, 0, 255]
```

| Param         | Meaning                                                     | Bigger →                                     |
| ------------- | ----------------------------------------------------------- | -------------------------------------------- |
| `gray`        | grayscale **float32**                                       | -                                            |
| `blockSize=2` | **neighborhood size** for gradient analysis (window W of M) | more robust, less precise, may merge corners |
| `ksize=3`     | **Sobel aperture**, **odd**                                 | smoother derivatives, coarser localization   |
| `k=0.04`      | free parameter of R (**0.04–0.06**)                         | changes the detected set                     |

- **Returns**: score matrix **same size as the image**, high R = corner.
- **`0.01 * corners.max()`** = threshold at **1 % of the best score** (0.05 = 5 % → fewer false positives).
- **`[0, 0, 255]`** = **red** in **BGR**.
- **`dilate`** = enlarge high-response blobs so marks are **visible** (display only).

### 5.3 Shi-Tomasi (exo3)

```python
corners = cv2.goodFeaturesToTrack(gray, maxCorners=100, qualityLevel=0.01, minDistance=10)
for c in corners.astype(int): x, y = c.ravel(); cv2.circle(result, (x, y), 4, (0,0,255), -1)
```

| Param               | Meaning                                                                   |
| ------------------- | ------------------------------------------------------------------------- |
| `gray`              | **grayscale**, 8-bit or float32, **single channel**                       |
| `maxCorners=100`    | **maximum** returned (fewer if fewer valid)                               |
| `qualityLevel=0.01` | **multiplier of the best corner's score**: reject below 1 % of it         |
| `minDistance=10`    | min **Euclidean** distance between kept corners → **even spatial spread** |
| output              | **float32**, shape **(N, 1, 2)** → `astype(int)`, `ravel()`               |

Implements **Shi-Tomasi** (or **Harris** if specified; 📌 `useHarrisDetector=True`). 📌 Score **min(λ₁, λ₂)**.
Answers: ↑qualityLevel → fewer, stronger · ↑minDistance → more spread · **for tracking** because it returns a **limited set of strong, well-separated, stable corners** (input of **Lucas–Kanade**).
Example: best = 2000, qualityLevel 0.05 → reject < **100**.

### 5.4 FAST (exo4)

```python
fast = cv2.FastFeatureDetector_create()
keypoints = fast.detect(gray, None)            # None = no mask = whole image
cv2.drawKeypoints(image, keypoints, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
fast.setThreshold(50); fast.setThreshold(20)   # experiment
```

Output: **list of `cv2.KeyPoint`** (x, y, size…), **no descriptors**. Default run: **> 7000 points**. Conclusion: **lower threshold → more points but also more less-discriminant ones**. 📌 OpenCV default threshold = 10.

### 5.5 SIFT (exo5)

```python
sift = cv2.SIFT_create()
keypoints, descriptors = sift.detectAndCompute(gray, None)   # descriptors.shape = (N, 128)
```

Robust to **scale, rotation, brightness**, some geometric transforms. Each keypoint: **position, size, orientation, response, octave**. Descriptor: **128 values** (float).

### 5.6 ORB (exo6) = **O**riented **F**AST + **R**otated **B**RIEF

```python
orb = cv2.ORB_create(nfeatures=500)
keypoints, descriptors = orb.detectAndCompute(gray, None)    # (N, 32) bytes
```

**FAST detection + BRIEF-inspired binary description + orientation** (rotation robustness).

|            | SIFT            | ORB                     |
| ---------- | --------------- | ----------------------- |
| descriptor | **float**       | **binary**              |
| size       | **128**         | **32 bytes** (256 bits) |
| matching   | **L2**          | **Hamming**             |
| speed      | **more costly** | **generally faster**    |
| rotation   | yes             | yes                     |

```
 L2      (1,2,3) vs (4,6,3)  → √(9+16+0) = 5
 Hamming 10110010 vs 10011010 → XOR 00101000 → 2 bits differ   (XOR + popcount = very fast)
```

### 5.7 SURF (exo7)

```python
surf = cv2.xfeatures2d.SURF_create(hessianThreshold=400)
keypoints, descriptors = surf.detectAndCompute(gray, None)
```

- Based on **fast approximations of the Hessian determinant** + **Haar-type filter responses**.
- Options: descriptor **64 or 128**, mode **Upright or Normal**; methods `detect()`, `compute()`.
- **Non-free**: `pip install opencv-contrib-python` (contrib = extra modules not in the stable core); with **4.11.0**, `xfeatures2d` exists but SURF isn't built with **`OPENCV_ENABLE_NONFREE=ON`** → **native build with Visual Studio 2022 + CMake**, install into **Anaconda**. Modern TP: use **SIFT & ORB**, SURF = historical comparison.
- `hessianThreshold=400`: keep points whose Hessian determinant > 400 (higher → fewer).

### 5.8 Matching with BFMatcher (exo8)

```python
img1 = cv2.imread("object.jpg", 0); img2 = cv2.imread("scene.jpg", 0)   # 0 = grayscale
bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=True)
matches = sorted(bf.match(des1, des2), key=lambda x: x.distance)       # best first
cv2.drawMatches(img1, kp1, img2, kp2, matches[:50], None, flags=2)      # 50 best
```

**Brute force** = each descriptor of image 1 vs **all** descriptors of image 2 → closest.

```mermaid
flowchart TB
    D["Which descriptor?"] --> F["Float: SIFT, SURF"]
    D --> B["Binary: ORB, BRIEF, BRISK"]
    F --> L2["cv2.NORM_L2<br/>Euclidean distance"]
    B --> HM["cv2.NORM_HAMMING<br/>count differing bits"]
    L2 --> CC1["crossCheck True for a quick sort<br/>or False if followed by a ratio test"]
    HM --> CC2["crossCheck True"]
```

**crossCheck** (default **False**): keep A↔B **only if B is A's best AND A is B's best** → reciprocal, consistent matches, fewer aberrant lines → **alternative to Lowe's ratio test**.

```
 A1 → B1   B1 → A1   ✔ mutual → kept
 A2 → B1   B1 → A1   ✘ B1 prefers A1 → dropped
```

📌 Ratio test: `knnMatch(k=2)` + keep if best < 0.75 × second best (crossCheck False). 📌 `flags=2` = do **not draw unmatched points**.

### 5.9 RANSAC & homography (exo9)

**RANSAC = RANdom SAmple Consensus** (_Consensus d'Échantillonnage Aléatoire_): **iterative**; finds the best model in **very noisy data**, **ignoring outliers**. **Least squares** "tries to please everyone" → **distorted by gross errors**; RANSAC keeps the **majority group that agrees** (consensus).

```
 Least squares                     RANSAC
   •      ╱  ← pulled by           •           ← outlier ignored
       ╱•                             ──•──•──•──•──  ← fits the consensus
   •╱•  •                            •
  ╱   •           •  outlier                 •  outlier ignored
```

```mermaid
flowchart TB
    P["Matches, many wrong"] --> R1["Pick 4 random matches<br/>minimal sample"]
    R1 --> R2["Compute homography H"]
    R2 --> R3["Count inliers<br/>reprojection error below threshold"]
    R3 --> R4{"Best so far?"}
    R4 -->|yes| R5["Keep H"]
    R4 -->|no| R6["Discard"]
    R5 --> R7["Repeat N times"]
    R6 --> R7
    R7 --> R1
    R7 --> OUT["Final H from largest consensus<br/>project object corners into scene"]
```

**Pipeline**: Object image → SIFT → Keypoints + Descriptors → Matching → Good matches → RANSAC → Homography → Localization.
⚠ exo9 code in the handout = exo8 copy (no homography computed). 📌 Completion: `H, mask = cv2.findHomography(src, dst, cv2.RANSAC, 5.0)` → `cv2.perspectiveTransform(corners, H)` → `cv2.polylines(...)`; `mask` = 1 inlier / 0 outlier.

| Fundamental question        | Answer (with the reasoning)                                                                                                                                       |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Why ≥ 4 correspondences?    | H = 3×3 **up to scale** → **8 unknowns (DOF)**; each pair gives **2 equations** (x′, y′) → 8/2 = **4** (no 3 collinear)                                           |
| Why RANSAC?                 | matches always contain **outliers**; least squares would be pulled; RANSAC follows the **consensus**                                                              |
| Inlier?                     | correspondence **consistent with the model**                                                                                                                      |
| Outlier?                    | **aberrant** correspondence, inconsistent, **ignored**                                                                                                            |
| Bad correspondences?        | fewer than 4 inliers / outliers dominate → **wrong or no H** → mislocated, distorted frame                                                                        |
| When is a homography valid? | **planar scene** (book, poster, painting) · **camera pure rotation** (panorama) · scene **far enough** to be ≈ planar. ✘ 3D scene + translating camera (parallax) |

---

## 6. OpenCV API master table

| Function                                                                              | Purpose                    | Key arguments (TP values)   |
| ------------------------------------------------------------------------------------- | -------------------------- | --------------------------- |
| `cv2.imread(path)` / `(path, 0)` / `(path, cv2.IMREAD_GRAYSCALE)`                     | read (BGR) / read gray     | -                           |
| `cv2.cvtColor(img, cv2.COLOR_BGR2RGB / COLOR_BGR2GRAY)`                               | color conversion           | -                           |
| `cv2.imwrite(name, img)`                                                              | save (expects BGR)         | -                           |
| `cv2.blur(img, (k,k))`                                                                | mean                       | 3, 5, 8, 12, 15             |
| `cv2.filter2D(img, -1, kernel)`                                                       | custom convolution         | −1 = same depth             |
| `cv2.GaussianBlur(img, (k,k), σ)`                                                     | Gaussian                   | odd k; σ 0 → auto; σ 1/5/10 |
| `cv2.medianBlur(img, k)`                                                              | median                     | 5                           |
| `cv2.bilateralFilter(img, d, sColor, sSpace)`                                         | edge-preserving            | 9, 75, 75                   |
| `cv2.Sobel(img, cv2.CV_64F, dx, dy, ksize)`                                           | 1st derivative             | (1,0) x · (0,1) y · ksize 3 |
| `cv2.magnitude(x, y)`                                                                 | √(x²+y²)                   | float32 inputs              |
| `cv2.convertScaleAbs(img)`                                                            | abs → uint8                | display                     |
| `cv2.Laplacian(img, cv2.CV_64F)`                                                      | 2nd derivative             | -                           |
| `cv2.Canny(img, low, high)`                                                           | edges                      | 50/150, 100/200, 150/250    |
| `cv2.cornerHarris(gray32, blockSize, ksize, k)`                                       | Harris score map           | 2, 3, 0.04                  |
| `cv2.dilate(img, None)`                                                               | enlarge marks              | 3×3 default                 |
| `cv2.goodFeaturesToTrack(gray, maxCorners, qualityLevel, minDistance)`                | Shi-Tomasi                 | 100, 0.01, 10               |
| `cv2.FastFeatureDetector_create()` → `.detect(gray, None)`, `.setThreshold(t)`        | FAST                       | 50, 20                      |
| `cv2.SIFT_create()` → `.detectAndCompute(gray, None)`                                 | SIFT                       | (N,128)                     |
| `cv2.ORB_create(nfeatures)`                                                           | ORB                        | 500 → (N,32)                |
| `cv2.xfeatures2d.SURF_create(hessianThreshold)`                                       | SURF (contrib, non-free)   | 400                         |
| `cv2.drawKeypoints(img, kps, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)` | draw with size/orientation | -                           |
| `cv2.BFMatcher(norm, crossCheck)` → `.match(d1, d2)`                                  | brute-force matching       | NORM_L2, True               |
| `cv2.drawMatches(i1, k1, i2, k2, matches[:50], None, flags=2)`                        | draw matches               | 50 best                     |
| `cv2.circle / cv2.line / cv2.rectangle(img, …, color, thickness)`                     | drawing                    | thickness −1 = filled       |
| `np.clip(a, 0, 255)` · `astype(np.uint8)`                                             | keep valid 8-bit           | -                           |

---

## 7. Every number in the course

| Topic              | Numbers                                                                                                                                                                                               |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Gray levels        | 0 black · 255 white · 8 bits = 256 · 12/14/16 bits = 4096/16 384/65 536                                                                                                                               |
| Color              | 3 × 8 bits → 256³ = **16 777 216**                                                                                                                                                                    |
| Definition example | 1600 × 1200                                                                                                                                                                                           |
| Quantization slide | 6, 4, 3, 2, 1 bit(s)                                                                                                                                                                                  |
| Sampling slide     | 256², 128², 64², 32²                                                                                                                                                                                  |
| OpenCV             | Intel → Willow Garage **2008** → Itseez → Intel **2016** · NVidia CUDA **Sept 2010** · BSD · **>2500** (slide 8: ≥2700) algorithms · **>60 000** users · **>36 M** downloads · **4.8.0, 2 July 2023** |
| Harris             | k **0.04** (TP: 0.04–0.06) · σ **1.5** · Fig 1.7: 230 / 600 / 966 / 2965 / >15 000 for k 0.01→0.05 on **1024×768** · 8-component descriptor                                                           |
| FAST               | radius **3** · **16** pixels · arc **> 3/4** · test **1, 5, 9, 13** · rejection at **1/4** of comparisons · Fig: **15/16**                                                                            |
| SURF               | **0.9** · region **20s × 20s** · Haar **2s** · Gaussian **3.3s** · **4×4** cells × 4 values = **64**                                                                                                  |
| SIFT               | **26** neighbors (8+9+9) · σ = **half window** (σ = 4 for 8×8) · **8** orientations · **16×16 → 4×4 → 128** · σₙ 0.5, σ₀ 1.6·2^(1/S), S = 3, O = 3                                                    |
| TP7 noise          | Gaussian (0, **25**) · salt-pepper **5 %** · uniform (**−30, 30**)                                                                                                                                    |
| TP7 MSE            | mean **322.10** · Gaussian **261.75** · median **332.20** · bilateral **260.14**                                                                                                                      |
| TP7 kernels        | 1/9 · 1/16 · 1/273 · 1/1003 · Canny 1/159 · sharpen center 5                                                                                                                                          |
| TP7 Canny          | (50,150) (100,200) (150,250), blur 5×5                                                                                                                                                                |
| TP8 Harris         | blockSize 2 · ksize 3 · k 0.04 · threshold 1 % (or 5 %)                                                                                                                                               |
| TP8 Shi-Tomasi     | 100 · 0.01 · 10 · output (N,1,2) float32                                                                                                                                                              |
| TP8 FAST           | > 7000 points · thresholds 50 / 20                                                                                                                                                                    |
| TP8 SIFT / ORB     | 128 floats / 500 features, 32 bytes                                                                                                                                                                   |
| TP8 SURF           | hessianThreshold 400 · 64/128 · contrib **4.11.0** · NONFREE=ON · VS **2022** + CMake                                                                                                                 |
| TP8 matching       | NORM_L2 · crossCheck True · 50 best · flags 2                                                                                                                                                         |
| Homography         | 3×3 · 8 DOF · **4** correspondences                                                                                                                                                                   |

---

## 8. Traps that cost points ⚠

| Trap                         | Correct statement                                                                                                       |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| definition vs resolution     | definition = **pixels W×H**; resolution = **pixels per length (dpi/ppp)**                                               |
| sampling vs quantization     | sampling = **space**; quantization = **values**                                                                         |
| binarization                 | = **quantization on 1 bit** (not sampling)                                                                              |
| "zone R(x,y) gets one value" | that's **sampling**                                                                                                     |
| vector formats               | **PDF, EPS, AI, SVG**; TIFF is raster                                                                                   |
| GIF vs PNG                   | GIF = limited colors; PNG = millions of colors                                                                          |
| bits vs bytes                | W×H×3 for RGB in **bytes**; ×8 for bits                                                                                 |
| CV and DL                    | CV **overlaps** DL, not contained in it                                                                                 |
| BGR                          | `[0,0,255]` = **red** in OpenCV                                                                                         |
| median                       | **non-linear**; best for **salt & pepper**                                                                              |
| kernel sums                  | smoothing/sharpen **= 1**; Sobel/Laplacian **= 0**                                                                      |
| CV_64F                       | keeps **negative** derivatives                                                                                          |
| Laplacian                    | **2nd** derivative → **more** noise-sensitive                                                                           |
| NMS in Canny                 | **thins** edges                                                                                                         |
| weak Canny pixel             | kept **only if connected** to a strong edge                                                                             |
| lower MSE                    | **not** necessarily better visually                                                                                     |
| Harris eigenvalues           | one big + one small = **edge**                                                                                          |
| large derivative mask        | less noise **but** slower and **worse localization**                                                                    |
| `dilate`                     | for **display** only                                                                                                    |
| `qualityLevel`               | **relative** to the best score                                                                                          |
| `maxCorners`                 | a **maximum**, not a minimum                                                                                            |
| FAST                         | **no derivatives, no descriptor**                                                                                       |
| SURF vs SIFT                 | SURF = **Hessian det + Haar, 64**; SIFT = **DoG + gradient histograms, 128**                                            |
| DoG vs LoG                   | DoG used because LoG is **costly**                                                                                      |
| ORB                          | binary 32 bytes → **Hamming**                                                                                           |
| crossCheck default           | **False**                                                                                                               |
| homography                   | **4** correspondences, valid for **planes** / pure rotation                                                             |
| repeatability                | evaluates the **detector**; information content → **descriptor**; recall/precision → **descriptor + matching strategy** |
| recall vs precision          | recall ÷ **to find**; precision ÷ **made**                                                                              |

---

## 9. Ready-made answers for open questions ✍️

Each answer = claim + reason, the format examiners reward.

1. **Why is a digital image "sampled and quantized"?** The scene is continuous in space and in intensity; the sensor keeps values only at a finite grid of positions (sampling) and codes each on a finite number of levels (quantization). Both reduce information irreversibly.
2. **Why reduce quantization bits, and what's the cost?** Fewer bits = less storage; cost = distortions, false contours, information loss (1 bit = binary).
3. **Why binarize?** Objects become very easy to identify; but results usually need cleaning (small noise particles) and shape analysis.
4. **Why are corners better interest points than edges?** At a corner the signal changes in every direction (both eigenvalues of M large), so the point is uniquely localized and repeatable; along an edge, sliding doesn't change the content (ambiguity); corners are also few and close to human visual estimation.
5. **Why does Harris use a Gaussian and thresholds?** Without smoothing, noise pixels respond like corners (σ = 1.5); thresholding H removes weak, unstable responses; non-extrema suppression removes adjacent duplicates.
6. **Why is FAST fast?** No derivatives: only intensity comparisons on a 16-pixel circle, with an early rejection test on 4 pixels (1/4 of the comparisons).
7. **Why do SURF/SIFT exist?** Harris/FAST work at a single scale; when an object changes size (distance), neighborhoods no longer match; SURF/SIFT search extrema across scales and attach a scale to each point.
8. **Why DoG in SIFT?** It approximates the Laplacian of Gaussian at much lower cost (subtraction of two already-blurred images).
9. **Why weight SIFT gradients by a Gaussian?** To avoid abrupt descriptor changes when the window moves slightly and to give less importance to gradients far from the center.
10. **Why does SURF store Σ|dx|, Σ|dy| as well as Σdx, Σdy?** Signed sums cancel on oscillating patterns; absolute sums keep the polarity/energy information (stripes vs ramp vs flat).
11. **Gaussian vs mean?** Gaussian weights decrease with distance (center matters most), giving smoother results and better structure preservation; mean gives equal weights; both are linear and blur edges with bigger kernels.
12. **Why median for salt & pepper?** Impulses are extreme values; the median ignores them, while linear filters spread them to neighbors.
13. **Why blur before Canny / Laplacian?** Derivatives amplify noise (the 2nd derivative even more), creating false edges; smoothing first suppresses it.
14. **Effect of Canny thresholds?** Too low: noisy, cluttered edges; too high: missing, broken edges; between thresholds pixels survive only if connected to strong edges (hysteresis).
15. **Does a lower MSE mean a better image?** No - interpret according to the goal; MSE ignores perception, and here it's measured against the noisy input.
16. **Role of blockSize / ksize / k / dilate (Harris TP)?** Window of M / odd Sobel aperture / free parameter of R (0.04–0.06) / display enlargement.
17. **Effect of qualityLevel / minDistance; why Shi-Tomasi for tracking?** Stricter → fewer stronger corners / larger → more spread out; strong, well-separated, stable corners are ideal to track (Lucas–Kanade).
18. **FAST threshold 50 vs 20?** 20 detects more points, including less discriminant ones; 50 fewer, stronger.
19. **SIFT vs ORB?** Float 128 + L2 + costlier vs binary 32 bytes + Hamming + faster; both handle rotation.
20. **Why crossCheck?** Keeps only mutual best matches → removes many false positives; alternative to Lowe's ratio test.
21. **Homography questions** → see the table in 5.9 (8 DOF / 2 equations per pair = 4; RANSAC for outliers; planar scenes or pure rotation).

---

## 10. Active-recall flashcards (cover the right column)

| Question                              | Answer                                                  |
| ------------------------------------- | ------------------------------------------------------- |
| Visual cortex location?               | occipital lobe                                          |
| Sampling discretizes…?                | space                                                   |
| Quantization discretizes…?            | values (amplitude)                                      |
| Levels for 12 bits?                   | 4096                                                    |
| 1 bit quantization is called?         | binarization                                            |
| RGB colors at 8 bits?                 | 16 777 216                                              |
| 3000×2400 at 300 dpi?                 | 10 × 8 inches                                           |
| Vector formats in slide?              | PDF, EPS, AI, SVG                                       |
| OpenCV first developer?               | Intel                                                   |
| OpenCV license?                       | BSD                                                     |
| Willow Garage year?                   | 2008                                                    |
| Intel buys Itseez?                    | 2016                                                    |
| NVidia CUDA announcement?             | September 2010                                          |
| Version cited?                        | 4.8.0, 2 July 2023                                      |
| Global vs local features?             | whole image/regular zones vs after segmentation/edges   |
| Two reasons to reduce representation? | computation time, robustness                            |
| Normalized histogram sum?             | 1                                                       |
| Texture definition?                   | spatial repetition of a pattern in different directions |
| Structural texture suits?             | macroscopic textures                                    |
| Contour via 2nd derivative?           | zero-crossings of the Laplacian                         |
| Edge (_arête_) definition?            | straight line separating two half-planes                |
| Harris built on whose detector?       | Moravec                                                 |
| Harris Taylor order?                  | 1st                                                     |
| H formula?                            | det(M) − k·trace(M)²                                    |
| α big, β small?                       | edge                                                    |
| Harris σ?                             | 1.5                                                     |
| Harris k?                             | 0.04                                                    |
| Harris color descriptor size?         | 8                                                       |
| FAST radius / pixels?                 | 3 / 16                                                  |
| FAST arc condition?                   | > 3/4 of perimeter                                      |
| FAST quick-test pixels?               | 1, 5, 9, 13                                             |
| FAST descriptor?                      | none                                                    |
| SURF measure?                         | determinant of approximated Hessian                     |
| SURF factor?                          | 0.9                                                     |
| SURF region / Haar / Gaussian?        | 20s / 2s / 3.3s                                         |
| SURF size?                            | 64                                                      |
| SIFT author?                          | David Lowe                                              |
| SIFT neighbors?                       | 26                                                      |
| DoG instead of?                       | LoG (costly)                                            |
| SIFT size?                            | 4×4×8 = 128                                             |
| Recall formula?                       | correct / to find                                       |
| Precision formula?                    | correct / made                                          |
| Criterion with entropy?               | information content                                     |
| % of repeated points?                 | repeatability                                           |
| Median best for?                      | salt & pepper                                           |
| GaussianBlur σ = 0?                   | computed from kernel size                               |
| Lowest MSE in TP?                     | bilateral (260.14)                                      |
| Sobel ddepth & why?                   | CV_64F, keep negatives                                  |
| Sharpen kernel center?                | 5                                                       |
| Canny steps?                          | blur, gradient, NMS, double threshold, hysteresis       |
| Harris red color in BGR?              | [0, 0, 255]                                             |
| goodFeaturesToTrack output?           | float32 (N, 1, 2)                                       |
| ORB = ?                               | Oriented FAST + Rotated BRIEF                           |
| ORB size / norm?                      | 32 bytes / Hamming                                      |
| SIFT norm?                            | L2                                                      |
| crossCheck default?                   | False                                                   |
| SURF install flag?                    | OPENCV_ENABLE_NONFREE=ON                                |
| RANSAC = ?                            | RANdom SAmple Consensus                                 |
| Min pairs for homography?             | 4                                                       |

---

## 11. Last-minute 60-second review

```
IMAGE  = sampled (space) + quantized (values) · 2ⁿ levels · 0 black 255 white · RGB 16.7 M · OpenCV = BGR
SIZE   = definition (px) ≠ resolution (dpi) · inches = px / dpi
OPENCV = Intel → Willow Garage 2008 → Itseez → Intel 2016 · BSD · NVidia CUDA 2010 · 4.8.0 (2 Jul 2023)
FEAT.  = global (histogram, Fourier, texture) vs local (edges, corners, keypoints)
EDGE   = max of gradient OR zero-crossing of Laplacian
HARRIS = M from Ix, Iy · H = det − k·tr² · k 0.04 · σ 1.5 · eigen: small/small uniform, big/small edge, big/big corner
FAST   = circle 16 px r=3 · arc > 3/4 · test 1-5-9-13 · no derivative, no descriptor
SURF   = Hessian det (0.9) · Haar · 20s · 4×4×4 = 64
SIFT   = Gaussian scale space · DoG · 26 neighbors · 4×4×8 = 128 · Lowe
EVAL   = recall (÷ to find) · precision (÷ made) · repeatability (detector) · info content (entropy) · complementarity
FILTER = mean (equal) · Gaussian (weighted, before Canny) · median (salt-pepper, non-linear) · bilateral (keeps edges)
DERIV  = Sobel Σ=0, CV_64F · Laplacian 2nd order, noise-sensitive · sharpen center 5
CANNY  = blur → gradient → NMS (thin) → 2 thresholds → hysteresis
MATCH  = float → L2 · binary → Hamming · crossCheck = mutual best (default False)
RANSAC = random 4 → H → count inliers → keep best · ignores outliers · homography = 8 DOF → 4 pairs · planes
```
