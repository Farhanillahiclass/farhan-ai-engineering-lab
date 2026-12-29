# Phishing URL Detector

A Streamlit educational prototype that classifies a URL as likely legitimate or phishing using URL-string features and a distance-weighted K-Nearest Neighbors model.

**Scope:** the detector analyses the URL text only. It does not open the destination page, inspect page content, verify domain ownership, or check live reputation.

## How it works

1. Accepts a URL string or a batch of URLs from CSV.
2. Extracts 31 lexical, length, hostname, and suspicious-pattern features.
3. Applies the saved preprocessing/model pipeline.
4. Returns a predicted class and model score in the Streamlit interface.

The documented deployed classifier is distance-weighted KNN with (k=11). The feature-extraction module is shared by training and inference.

## Requirements

- Python 3.10 or newer, as stated in the source README.
- Dependencies listed in `requirements.txt`.
- Development/test dependencies listed in `requirements-dev.txt`.

## Install and run

Create an environment:

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Git Bash**
```bash
source .venv/Scripts/activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install runtime dependencies and launch the app:

```bash
python -m pip install -r requirements.txt
streamlit run src/app.py
```

The repository includes saved model artefacts for the documented app flow. Retraining requires obtaining the raw datasets separately; follow the source README and training scripts for dataset details.

## Run tests

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Then run:

```bash
pytest tests/ -v
```

The source README reports 28 automated tests. Re-run them in your environment to confirm the current checkout.

## Project contents

- `src/url_features.py` — URL feature extraction
- `src/train.py` — training and evaluation
- `src/evaluate_cross_dataset.py` — separate benchmark workflow
- `src/app.py` — Streamlit application
- `models/` — saved model and preprocessing artefacts
- `notebooks/` — exploratory analysis
- `reports/` — evaluation summaries
- `tests/` — automated tests

## Limitations and safe use

A high model score is not proof that a URL is safe. False positives and false negatives are possible, and phishing patterns change over time. Do not use this tool as the sole security control or as permission to open a suspicious link. It is an educational prototype, not a production security product.

## License

See the included `LICENSE` file.
