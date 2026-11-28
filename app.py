import streamlit as st
from PIL import Image

st.set_page_config(page_title="VetScan AI", page_icon="🔬", layout="wide")

st.markdown("""
<style>
.stApp {background:#f3f1e9;color:#18302d}
section[data-testid="stSidebar"] {background:#102a29}
section[data-testid="stSidebar"] * {color:#f3f1e9}
.hero {padding:2.2rem;border-radius:16px;background:#173c38;color:#f3f1e9}
.hero h1 {font-family:Georgia,serif;font-size:3.6rem;line-height:1.0}
.hero em {color:#c9ee79}
.metric {background:#e8e9dd;padding:1.1rem;border-radius:12px}
.small {color:#718078}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("## VETSCAN **AI**")
st.sidebar.caption("Veterinary AI · Computer vision · 2026")
pages = ["Overview", "Project", "Workflow", "Recorded results", "Image workspace", "About"]
if "page_nav" not in st.session_state:
    st.session_state.page_nav = "Overview"

def go_to(destination):
    st.session_state.page_nav = destination

page = st.sidebar.radio("Explore", pages, key="page_nav")

st.markdown('<div class="hero"><p>VETERINARY AI / COMPUTER VISION / 2026</p><h1>Seeing the cell.<br><em>Supporting the clinical eye.</em></h1><p>An independent project by Danjuma Muhibbah Yunusa</p></div>', unsafe_allow_html=True)
st.caption("Research and educational prototype — not a diagnostic device or substitute for veterinary clinical judgement.")

if page == "Overview":
    st.header("VetScan AI")
    st.write("Exploring how computer vision can help identify tumour-cell patterns in canine cytology images, connecting veterinary pathology with practical artificial intelligence.")
    a,b,c = st.columns(3)
    a.metric("Detection approach", "YOLO")
    b.metric("Tumour categories", "4")
    c.metric("Image workflow", "Prototype")
    st.subheader("Explore the project")
    x,y = st.columns(2)
    with x:
        if st.button("View project details", use_container_width=True):
            go_to("Project")
            st.rerun()
    with y:
        if st.button("Open image workspace", use_container_width=True):
            go_to("Image workspace")
            st.rerun()
    st.markdown("[Open the existing live prototype](https://canine-tumor-detection-6crvpv.v2.appdeploy.ai/)")

elif page == "Project":
    st.header("From cytology images to computer vision")
    st.write("VetScan AI is a canine tumour-cell detection prototype built around an object-detection workflow trained to locate four tumour-cell categories in cytology images.")
    st.write("Developed from a veterinary medicine perspective, the project brings together Python, deep learning and cytological pattern recognition. It explores a diagnostic-support workflow, not a replacement for professional veterinary interpretation.")
    st.subheader("Target categories")
    cols = st.columns(4)
    for col, name, desc in zip(cols, ["Histiocytoma", "Lymphoma", "Mast cell tumour", "TVT"], ["Canine round-cell tumour", "Lymphoid cell neoplasia", "Mast-cell tumour category", "Transmissible venereal tumour"]):
        with col:
            st.markdown("### " + name)
            st.caption(desc)

elif page == "Workflow":
    st.header("A model trained to locate patterns")
    st.write("The original workflow was developed and documented in Jupyter Notebook using Python and the Ultralytics YOLO framework.")
    steps = [
        ("01 · Annotated images", "Canine cytology images organised into training, validation and test splits."),
        ("02 · Model training", "YOLO object detection with 640-pixel images, batch size 8 and AdamW optimiser."),
        ("03 · Model evaluation", "Review of historical validation output, with further independent validation needed."),
        ("04 · Prototype interface", "ONNX model export and a browser-based image-upload and annotated-detection experience.")
    ]
    for title, detail in steps:
        st.subheader(title)
        st.write(detail)
    st.code('from ultralytics import YOLO\n\nmodel = YOLO("weights/best.pt")\nresults = model.predict(source="sample_images/example_cytology.jpg", conf=0.25, save=True)\nfor result in results:\n    display(result.plot())', language="python")

elif page == "Recorded results":
    st.header("What the saved run reported")
    st.caption("Historical training output transcribed from the original portfolio; not independently reproduced here.")
    cols = st.columns(4)
    for col, label, value in zip(cols, ["Precision", "Recall", "mAP @ 0.50", "mAP @ 0.50:0.95"], ["77.8%", "86.5%", "90.0%", "59.1%"]):
        col.metric(label, value)
    st.subheader("Experiment snapshot")
    st.table({"Measure":["Training images","Validation images","Validation instances","Configured epochs","Image size","Framework"],"Recorded value":["821","132","4,769","50","640 × 640","Ultralytics YOLO"]})
    st.warning("These figures have not been independently reproduced for this portfolio. Per-class metrics, external validation and veterinary-pathologist review are still required before making claims about clinical performance.")

elif page == "Image workspace":
    st.header("Image workspace")
    st.write("Upload a cytology image to preview it. This version does not run model inference because trained model weights are not yet included.")
    uploaded = st.file_uploader("Choose a cytology image", type=["png","jpg","jpeg"])
    if uploaded:
        img = Image.open(uploaded)
        st.image(img, caption="Uploaded image preview", use_container_width=True)
        st.info("Preview only — no tumour class or confidence score has been generated.")
    else:
        st.info("Choose a JPG or PNG image to see its preview here.")
    st.markdown("[Open the existing live prototype](https://canine-tumor-detection-6crvpv.v2.appdeploy.ai/)")

elif page == "About":
    st.header("Veterinary medicine meets emerging AI")
    st.subheader("Danjuma Muhibbah Yunusa")
    st.write("Doctor of Veterinary Medicine graduate of the University of Abuja, Nigeria.")
    st.write("My interests sit at the intersection of veterinary pathology, infectious diseases, diagnostics and artificial intelligence. VetScan AI is part of my effort to build practical experience in Python, machine learning and computer vision while exploring how emerging technologies can support veterinary diagnostic workflows.")
    st.write("**Focus areas:** Veterinary pathology · Python · Jupyter · YOLO · Computer vision · ONNX")
    st.markdown("[Contact me](mailto:muhibbahdanjuma@gmail.com)")

st.divider()
st.caption("Independent veterinary AI project · 2026 | Research & educational prototype only.")
