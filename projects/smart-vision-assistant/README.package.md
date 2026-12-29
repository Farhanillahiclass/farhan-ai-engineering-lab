# Smart Vision Assistant Pro

An interactive computer-vision notebook that combines image preprocessing, OCR, and object detection using OpenCV and Tesseract.

## Features

- Accepts an uploaded image or image URL; webcam input is supported in compatible environments such as Google Colab.
- Uses grayscale conversion, Gaussian blur, and Otsu thresholding for OCR preprocessing.
- Extracts text through `pytesseract`, which calls the separate Tesseract OCR engine.
- Uses MobileNet-SSD through OpenCV DNN for object detection.
- Falls back to an OpenCV Haar Cascade face detector if the MobileNet-SSD model cannot be loaded.
- Displays annotated results and saves analysis history.

**Model clarification:** this notebook uses MobileNet-SSD and Haar Cascade fallback. It does not use YOLO.

## Requirements

Install the Python packages listed in `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

The Tesseract OCR engine is a separate system installation; installing the Python `pytesseract` package alone is not enough. On Windows, install the engine separately and ensure the executable is discoverable by the notebook. Model files required by MobileNet-SSD inference may also need to be downloaded or made available, depending on the runtime.

## Run the notebook

Open `smart-vision-assistant.ipynb` in Kaggle, Google Colab, Jupyter Notebook, JupyterLab, or VS Code.

1. Run the environment/setup cell.
2. If the environment restarts, run the notebook from the top again.
3. Execute cells in order.
4. Use the interactive panel to provide an image and inspect the results.

Kaggle does not support the notebook's documented live webcam flow. Local and hosted environments can differ in access to model files and system executables.

## Pipeline

```text
Image input
   |
   v
Preprocessing
   |
   +--> OCR: pytesseract -> Tesseract engine
   |
   +--> Object detection: MobileNet-SSD
              |
              +--> fallback: Haar Cascade face detector
   |
   v
Annotated output and saved history
```

## Limitations

OCR and object labels can be wrong, particularly for low-quality, rotated, occluded, or unusual images. The Haar Cascade fallback detects faces only; it is not equivalent to the 20-class MobileNet-SSD detector. A confidence threshold is a display filter, not a guarantee of correctness. Do not use this prototype for identity decisions, surveillance, or safety-critical interpretation.

## License

See the included `LICENSE` file.
