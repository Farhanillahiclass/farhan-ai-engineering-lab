<p align="center"><a href="./smart-vision-assistant.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Complete%20Project%20ZIP-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Download Smart Vision Assistant Pro project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Smart Vision Assistant Pro isometric project banner" width="100%"></p>

# 🧠 Smart Vision Assistant Pro

<p align="center"><a href="https://github.com/Farhanillahiclass/smart-vision-assistant-pro/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/smart-vision-assistant-pro?style=for-the-badge&logo=github&label=Star%20this%20repo" alt="Star this repository"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/OpenCV-25364a?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV"> <img src="https://img.shields.io/badge/Tesseract-OCR-25364a?style=for-the-badge&logo=tesseract&logoColor=white" alt="Tesseract OCR"> <img src="https://img.shields.io/badge/Pillow-25364a?style=for-the-badge&logo=pillow&logoColor=white" alt="Pillow"> <img src="https://img.shields.io/badge/NumPy-25364a?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/Matplotlib-25364a?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/ipywidgets-25364a?style=for-the-badge&logo=jupyter&logoColor=white" alt="ipywidgets"></p>

An interactive image & text recognition tool built with OpenCV, Tesseract OCR, and MobileNet-SSD — reads text from images and detects objects/faces in them, with automatic fallbacks so it never crashes.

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
- **Never crashes** — every stage is wrapped defensively; the app always prints a clear result or a clear explanation, never a silent blank output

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


## Technology stack

<img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/OpenCV-25364a?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV"> <img src="https://img.shields.io/badge/Tesseract-OCR-25364a?style=for-the-badge&logo=tesseract&logoColor=white" alt="Tesseract OCR"> <img src="https://img.shields.io/badge/Pillow-25364a?style=for-the-badge&logo=pillow&logoColor=white" alt="Pillow"> <img src="https://img.shields.io/badge/NumPy-25364a?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/Matplotlib-25364a?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/ipywidgets-25364a?style=for-the-badge&logo=jupyter&logoColor=white" alt="ipywidgets">


## Repository structure (verified)

```text
smart-vision-assistant-pro/
├── smart-vision-assistant.ipynb  # Main interactive notebook
├── requirements.txt
├── LICENSE
└── README.md

# Tesseract OCR engine is installed separately from the Python package.
```


## ⭐ Support this project

[Star this repository](https://github.com/Farhanillahiclass/smart-vision-assistant-pro/stargazers) · [Share this project](https://github.com/Farhanillahiclass/smart-vision-assistant-pro) · [Open an issue](https://github.com/Farhanillahiclass/smart-vision-assistant-pro/issues)

## 👋 Follow & connect

- [GitHub profile / Follow](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs)
- [Portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
- [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)

- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Kaggle profile](https://www.kaggle.com/muhammadfarhanmrs)
- [MRS official LinkedIn](https://www.linkedin.com/company/mrs-official/)
