<p align="center"><a href="./smart-vision-assistant.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download Smart Vision Assistant Pro project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Smart Vision Assistant Pro isometric project banner" width="100%"></p>

# 🧠 Smart Vision Assistant Pro

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Python-0891B2?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/OpenCV-0891B2?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV"> <img src="https://img.shields.io/badge/Tesseract-OCR-0891B2?style=for-the-badge&logo=tesseract&logoColor=white" alt="Tesseract OCR"> <img src="https://img.shields.io/badge/Pillow-0891B2?style=for-the-badge&logo=pillow&logoColor=white" alt="Pillow"> <img src="https://img.shields.io/badge/NumPy-0891B2?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/Matplotlib-0891B2?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/ipywidgets-0891B2?style=for-the-badge&logo=jupyter&logoColor=white" alt="ipywidgets"></p>

An interactive image and text recognition notebook built around OpenCV, Tesseract OCR and MobileNet-SSD. It combines OCR preprocessing, object detection, a Haar Cascade face-detection fallback, and an interactive image-analysis interface. This project uses MobileNet-SSD; YOLO is not part of this notebook's documented dependency stack.

[![Open in Kaggle](https://kaggle.com/static/images/open-in-kaggle.svg)](https://www.kaggle.com/code/muhammadfarhanmrs/smart-vision-assistant-pro)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1oewtBm0EB3Upxm9-jZaMCpup9L03h9m7?usp=sharing)

## ✨ Features

- **OCR (text extraction)** — Tesseract engine via `pytesseract`, with grayscale → Gaussian blur → Otsu adaptive thresholding pre-processing
- **Object detection** — MobileNet-SSD (20 object classes) via OpenCV's DNN module
- **Automatic fallback** — if MobileNet-SSD can't load in a given environment, the app automatically switches to OpenCV's built-in Haar Cascade face detector (no download, no `cv2.dnn` dependency) instead of crashing
- **80% confidence gate** — only results the model is genuinely confident about are shown
- **Interactive input panel** — paste an image URL, upload a file, or (on Google Colab) capture a photo live from your webcam
- **Auto-save & history** — every analyzed image and its result is saved automatically; browse everything with `show_history()`
- **One-click download** — bundle all saved results into a `.zip` with a built-in download button
- **Cross-platform** — runs cleanly on Kaggle, Google Colab, and local Jupyter/Anaconda (Windows, Mac, Linux)
- **Defensive error handling** — the notebook includes checks and fallback behaviour for selected setup and inference failures; this does not guarantee that every environment or input will succeed

## 🖥️ Where to run it

| Platform | Notes |
|---|---|
| **Kaggle** | [Run it here](https://www.kaggle.com/code/muhammadfarhanmrs/smart-vision-assistant-pro) — webcam capture is disabled (Kaggle blocks browser camera access), everything else works |
| **Google Colab** | [Run it here](https://colab.research.google.com/drive/1oewtBm0EB3Upxm9-jZaMCpup9L03h9m7?usp=sharing) — full feature set including live webcam capture |
| **Local (Jupyter/Anaconda)** | Works on Windows, Mac, and Linux — Windows users need to install the [Tesseract OCR engine](https://github.com/UB-Mannheim/tesseract/wiki) separately (the notebook detects this and tells you exactly what to do) |

## 🚀 Quick start

1. Open `smart-vision-assistant.ipynb` in Kaggle, Colab, or Jupyter
2. Run **Cell 1** (environment setup) — on Kaggle/Colab this restarts the kernel automatically, that's expected
3. Run all cells from the top again (`Run All`)
4. Use the interactive panel to paste a URL, upload a photo, or run the built-in demo

## 🧩 Pipeline

```
Raw image
   │
   ▼
Pre-processing (grayscale → Gaussian blur → Otsu adaptive threshold)
   │
   ▼
Model inference
   ├── OCR: pytesseract (Tesseract engine)
   └── Detection: MobileNet-SSD  →  (fallback) Haar Cascade face detector
   │
   ▼
80% confidence filter
   │
   ▼
Annotated visual output + auto-saved to vision_results/
```

## 📦 Requirements

See [`requirements.txt`](requirements.txt). Core dependencies:
- `opencv-contrib-python-headless`
- `pytesseract` (plus the Tesseract OCR *engine* installed separately — see platform notes above)
- `ipywidgets`
- `pillow`
- `matplotlib`
- `numpy`

## 📄 License

MIT — see [LICENSE](LICENSE).

## 👤 Author

**Muhammad Farhan**
[LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs) · [Kaggle](https://www.kaggle.com/muhammadfarhanmrs) · [GitHub](https://github.com/Farhanillahiclass)



## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Smart Vision Assistant Pro architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Smart Vision Assistant Pro modules" width="100%"></p>


## Repository structure (verified)

```text
smart-vision-assistant-pro/
├── smart-vision-assistant.ipynb  # Main interactive notebook
├── requirements.txt
├── LICENSE
└── README.md

# Tesseract OCR engine is installed separately from the Python package.
```



## Technical scope, inputs and outputs

This project is an interactive notebook workflow for image analysis. It combines image acquisition, preprocessing, OCR and object detection, then displays and saves annotated results.

| Stage | Implementation |
|---|---|
| Image input | File upload, image URL and supported Colab webcam capture |
| Preprocessing | Grayscale conversion, Gaussian blur and Otsu thresholding for OCR |
| Text extraction | pytesseract calling the separately installed Tesseract OCR engine |
| Object detection | MobileNet-SSD through OpenCV DNN |
| Fallback | Haar Cascade face detection if the MobileNet-SSD model cannot load |
| Filtering | Documented 80% confidence gate |
| Output | Annotated image and saved analysis history under vision_results |

### Environment requirements

The notebook is designed for Kaggle, Google Colab and local Jupyter/Anaconda. Kaggle does not support the documented live webcam flow. On Windows, installing the Python pytesseract package is not enough: the Tesseract OCR engine must also be installed and discoverable by the notebook. Model files and environment setup are required for MobileNet-SSD inference.

### Limitations and safe interpretation

Object labels and OCR output can be incorrect, especially with low-quality, rotated, occluded or unusual images. The Haar Cascade fallback is face detection only and is not equivalent to the 20-class MobileNet-SSD detector. The confidence gate is a display filter, not a guarantee of correctness. Do not use this prototype for identity decisions, surveillance or safety-critical interpretation.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)