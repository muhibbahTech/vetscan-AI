# VetScan AI

A Streamlit portfolio for an independent veterinary computer-vision project exploring canine tumour-cell detection in cytology images.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy
Deploy this repository through Streamlit Community Cloud. Select `app.py` as the main file.

## Current functionality
- Clickable sidebar navigation across project sections.
- Project overview, workflow and recorded training metrics.
- Cytology image upload and preview.
- Links to the existing prototype, dataset source and developer contact.

## Important limitation
The image workspace currently previews uploaded images only. It does not generate predictions because trained model weights are not included. Do not interpret this portfolio as a diagnostic device.
