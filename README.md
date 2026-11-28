# VetScan AI

A single-page Streamlit portfolio for an independent veterinary computer-vision project exploring canine tumour-cell detection in cytology images.

## Project focus

VetScan AI documents an object-detection workflow targeting four canine tumour-cell categories:

- Histiocytoma
- Lymphoma
- Mast cell tumour
- Transmissible venereal tumour (TVT)

The project brings together veterinary medicine, cytological pattern recognition, Python and the Ultralytics YOLO framework.

## Portfolio sections

- Project overview and target categories
- Model-development workflow and illustrative Python inference snippet
- Historical training metrics and experiment snapshot
- Dataset provenance and further validation priorities
- Image upload and preview workspace
- Developer background and contact link

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy

The repository is connected to Streamlit Community Cloud. Updates pushed to the default branch are normally picked up by the existing deployment; refresh the app after the deployment finishes.

## Important scientific limitations

The recorded metrics are historical values transcribed from saved training output and have not been independently reproduced for this portfolio. Independent external validation, per-class performance analysis, and review by qualified veterinary pathologists are still needed.

The Image Workspace in this Streamlit portfolio previews uploaded JPG and PNG images only. It does not run inference or generate predictions because model weights are not connected to this page. The separate prototype link is provided for exploration.

VetScan AI is a research and educational project, not a diagnostic device or substitute for veterinary clinical judgement.
