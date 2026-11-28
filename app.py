import streamlit as st
from PIL import Image

st.set_page_config(page_title="VetScan AI | Project Portfolio", page_icon="🔬", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&family=Public+Sans:wght@400;500;600;700&display=swap');
:root{--paper:#f3f1e9;--ink:#18302d;--deep:#102a29;--forest:#173c38;--lime:#c9ee79;--muted:#718078;--line:rgba(24,48,45,.16)}
html{scroll-behavior:smooth;scroll-padding-top:90px}
.stApp{background:var(--paper);color:var(--ink);font-family:'Public Sans',sans-serif}
header[data-testid="stHeader"]{background:rgba(243,241,233,.92)}
[data-testid="stToolbar"],[data-testid="stSidebar"],#MainMenu,footer{visibility:hidden;height:0}
.block-container{max-width:1180px;padding:1rem 2rem 3rem}
.topnav{position:sticky;top:0;z-index:99;display:flex;align-items:center;justify-content:space-between;padding:15px 0 18px;border-bottom:1px solid var(--line);background:rgba(243,241,233,.96);backdrop-filter:blur(12px)}
.brand{font-size:12px;font-weight:700;letter-spacing:.16em}.brand b{color:#6b8b48}
.navlinks{display:flex;gap:25px;align-items:center;font-size:11px;color:#66766e}.navlinks a{text-decoration:none;color:inherit}.navlinks a:hover{color:#66894a}
.navlinks .navcta{background:var(--deep);color:white;padding:11px 15px}
.hero{display:grid;grid-template-columns:1.08fr .92fr;gap:48px;align-items:center;padding:75px 0 82px;min-height:560px}
.eyebrow{font:9px 'DM Mono',monospace;letter-spacing:.14em;color:#728a79;text-transform:uppercase;margin:0 0 18px}
.eyebrow:before{content:' ';display:inline-block;width:7px;height:7px;border-radius:50%;background:#83a94d;margin-right:9px}
.byline{font-size:11px;color:#849087;margin-bottom:18px}
h1,h2,h3{color:var(--ink)} h1,h2{font-family:'Newsreader',Georgia,serif;font-weight:500;letter-spacing:-.045em}
h1{font-size:clamp(52px,6.5vw,86px);line-height:.94;margin:0 0 22px}h1 em,h2 em{color:#6c8c4d;font-weight:400}
.intro{max-width:510px;color:#697770;font-size:14px;line-height:1.9}
.hero-actions{display:flex;gap:13px;flex-wrap:wrap;margin-top:27px}.action{display:inline-block;padding:15px 18px;text-decoration:none;font-size:11px;font-weight:600}
.action.primary{background:var(--deep);color:white}.action.secondary{border:1px solid var(--line);color:var(--ink)}
.hero-index{display:flex;justify-content:space-between;max-width:450px;border-top:1px solid var(--line);padding-top:13px;margin-top:52px;color:#88938a;font:8px 'DM Mono',monospace;letter-spacing:.1em}
.visual{height:405px;position:relative;overflow:hidden;background:linear-gradient(145deg,#214a42,#102a29);color:#e5eddf;border-radius:3px}
.gridlines{position:absolute;inset:0;opacity:.18;background-image:linear-gradient(#dceed233 1px,transparent 1px),linear-gradient(90deg,#dceed233 1px,transparent 1px);background-size:34px 34px}
.visual-label{position:absolute;top:22px;left:24px;color:#a5bca6;font:8px 'DM Mono',monospace;letter-spacing:.12em}
.orbit{position:absolute;left:50%;top:49%;transform:translate(-50%,-50%);width:250px;height:250px;border:1px solid #c9ee7977;border-radius:50%}
.orbit.inner{width:190px;height:190px;border-style:dashed;animation:spin 34s linear infinite}
.nucleus{position:absolute;left:50%;top:49%;transform:translate(-50%,-50%) rotate(-18deg);width:130px;height:130px;border-radius:48% 52% 58% 42%;background:radial-gradient(circle at 35% 30%,#e8efbc 0 7%,#b9d681 8% 22%,#759f68 23% 45%,#315d53 68%);box-shadow:0 0 65px #c9ee7938,inset -12px -12px 20px #102a2966}
.nucleus i{position:absolute;width:14px;height:10px;border-radius:50%;background:#31574e}.nucleus i:nth-child(1){top:33px;left:31px}.nucleus i:nth-child(2){top:75px;left:70px}.nucleus i:nth-child(3){top:47px;left:88px}
.scan{position:absolute;padding:7px 9px;border:1px solid #c9ee79a6;background:#102a29b8;color:#dcebcf;font:8px 'DM Mono',monospace}.s1{top:29%;left:6%}.s2{top:57%;right:5%}.s3{bottom:18%;left:13%}
.visual-foot{position:absolute;bottom:20px;left:24px;right:24px;display:flex;justify-content:space-between;color:#a5bca6;font:8px 'DM Mono',monospace}
@keyframes spin{to{transform:translate(-50%,-50%) rotate(360deg)}}
.ticker{background:var(--lime);color:#2b432f;text-align:center;padding:15px 8px;font:9px 'DM Mono',monospace;letter-spacing:.13em}
.section{padding:90px 0;border-bottom:1px solid var(--line)}
.section-head{display:grid;grid-template-columns:1fr 1fr;gap:50px;align-items:start}
.section h2{font-size:clamp(42px,5vw,64px);line-height:.98;margin:0}
.copy{font-size:12px;line-height:1.9;color:#68766f}.copy .lead{font:500 22px/1.35 'Newsreader',Georgia,serif;color:var(--ink)}
.classgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:13px;margin-top:42px}
.classcard{border:1px solid var(--line);padding:18px;min-height:180px;background:#ffffff38}
.classcard small{font:9px 'DM Mono',monospace;color:#829086}.classcard h3{font:500 20px 'Newsreader',Georgia,serif;margin:17px 0 5px}.classcard p{font-size:10px;color:#859087;margin:0}
.cell{width:50px;height:50px;border:1px solid #b4c59e;border-radius:50%;display:grid;place-items:center;margin:17px 0 12px}
.cell i{width:25px;height:25px;border-radius:50%;background:radial-gradient(circle at 30% 30%,#e2edb5,#87a970 55%,#456d59);box-shadow:0 0 0 7px #8daa6d25}
.cell.c2 i{width:17px;height:17px;box-shadow:0 0 0 6px #9db88a,0 0 0 12px #9db88a28}.cell.c3 i{width:31px;height:31px}.cell.c4 i{width:22px;height:29px;border-radius:45% 55% 55% 45%;transform:rotate(35deg)}
.workflow{background:var(--deep);color:#edf0e5;padding:90px 0;margin:0 -2rem}.workflow-inner{max-width:1180px;margin:auto;padding:0 2rem}
.workflow h2{color:#edf0e5}.workflow h2 em{color:var(--lime)}.workflow .eyebrow{color:#b0c5a7}
.workflow-grid{display:grid;grid-template-columns:.9fr 1.1fr;gap:50px 75px}
.workflow-intro{max-width:360px;color:#a8b8ad;font-size:12px;line-height:1.9}
.steps{border-top:1px solid #ffffff2a}.step{display:grid;grid-template-columns:36px 1fr;gap:15px;padding:17px 0;border-bottom:1px solid #ffffff2a}
.step b{font:10px 'DM Mono',monospace;color:var(--lime)}.step h3{font:500 20px 'Newsreader',Georgia,serif;color:#edf0e5;margin:0 0 5px}.step p{font-size:10px;color:#a9b8ad;line-height:1.7;margin:0}
.codebox{grid-column:1/-1;background:#0b211f;border:1px solid #d3e8c52b}.codehead,.codefoot{display:flex;justify-content:space-between;padding:13px 18px;color:#91a99a;border-bottom:1px solid #ffffff20;font:8px 'DM Mono',monospace;letter-spacing:.1em}
.codebox pre{margin:0;padding:22px;color:#e0e9d9;overflow:auto;font:11px/1.8 'DM Mono',monospace}.codefoot{border:0;border-top:1px solid #ffffff20}
.results-grid{display:grid;grid-template-columns:1fr 1.05fr;gap:48px;align-items:start}
.metrics{display:grid;grid-template-columns:1fr 1fr;gap:10px}.metric{background:#e8e9dd;padding:19px;min-height:135px}.metric.feature{background:var(--lime)}
.metric span{font:8px 'DM Mono',monospace;letter-spacing:.1em;color:#718078}.metric strong{display:block;font:500 42px 'Newsreader',Georgia,serif;margin:13px 0}
.snapshot{border:1px solid var(--line);padding:19px 22px}.snapshot h3{font:9px 'DM Mono',monospace;letter-spacing:.13em;margin:0 0 14px;color:#718078}
.snaprow{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-top:1px solid var(--line);font-size:10px;color:#78857e}.snaprow b{color:var(--ink);text-align:right}
.note{font-size:10px;line-height:1.8;color:#7b8981;margin-top:18px}
.dataset{background:#e5e8d9;padding:75px 0;margin:0 -2rem}.dataset-inner{max-width:1180px;padding:0 2rem;margin:auto;display:grid;grid-template-columns:1fr 1fr;gap:70px}
.dataset h2{font-size:clamp(40px,5vw,59px)}.dataset p,.dataset li{font-size:11px;line-height:1.9;color:#65736b}
.dataset ul{list-style:none;padding:0;margin:18px 0}.dataset li{border-top:1px solid #18302d26;padding:9px 0 9px 18px;position:relative}.dataset li:before{content:'↗';position:absolute;left:0;color:#66894a}
.textlink{color:#456b39;text-decoration:none;border-bottom:1px solid #9eaf91;padding-bottom:3px;font-size:11px;font-weight:600}
.aboutgrid{display:grid;grid-template-columns:.45fr 1fr;gap:75px}.monogram{font:500 clamp(45px,7vw,80px)/1 'Newsreader',serif;color:#9eb08f;letter-spacing:-.08em}.monogram span{color:#68884a}
.aboutgrid p{font-size:11px;line-height:1.9;color:#68766e}.aboutgrid .lead{font:500 21px/1.4 'Newsreader',serif;color:var(--ink)}
.tags{display:flex;flex-wrap:wrap;gap:7px;margin:22px 0}.tags span{border:1px solid var(--line);padding:7px 9px;font:8px 'DM Mono',monospace;color:#66796d}
.workspace{background:#e8e9dd;padding:28px;margin-top:30px;border:1px solid var(--line)}
.workspace p{font-size:11px;line-height:1.8;color:#68766e}
.cta{background:#6e8c50;color:#f5f3e9;padding:42px 45px;margin:75px 0 35px;display:flex;justify-content:space-between;align-items:center;gap:25px}
.cta h2{font-size:clamp(35px,4vw,52px);color:#f5f3e9;margin:0 0 10px}.cta h2 em{color:#ddf39d}.cta p{font-size:10px;color:#e0ead5}
.cta a{background:var(--paper);color:#193a35;padding:14px 16px;text-decoration:none;font-size:10px;font-weight:700;white-space:nowrap}
.footer{border-top:1px solid var(--line);padding:20px 0;display:flex;justify-content:space-between;gap:15px;color:#879289;font:8px 'DM Mono',monospace;letter-spacing:.08em}
.disclaimer{text-align:center;background:#dfe4d6;color:#697970;padding:10px;font:8px 'DM Mono',monospace;letter-spacing:.08em}
div[data-testid="stFileUploader"]{background:#f3f1e9;padding:12px;border:1px dashed #9aaa91}
@media(max-width:800px){.block-container{padding:0 1.2rem 2rem}.topnav{align-items:flex-start}.navlinks{gap:11px;flex-wrap:wrap;justify-content:flex-end;font-size:9px}.hero,.section-head,.workflow-grid,.results-grid,.dataset-inner,.aboutgrid{grid-template-columns:1fr;gap:25px}.hero{padding:48px 0;min-height:0}.visual{height:340px}.classgrid{grid-template-columns:1fr 1fr}.workflow,.dataset{margin-left:-1.2rem;margin-right:-1.2rem}.workflow-inner,.dataset-inner{padding:0 1.2rem}.codebox{grid-column:auto}.cta{margin:45px 0 25px;padding:30px 22px;flex-direction:column;align-items:flex-start}.section{padding:65px 0}}
@media(max-width:480px){.navlinks a:not(.navcta){display:none}.hero h1{font-size:55px}.visual{height:300px}.orbit{width:210px;height:210px}.orbit.inner{width:160px;height:160px}.nucleus{width:110px;height:110px}.classgrid{gap:8px}.classcard{padding:13px;min-height:165px}.metrics{gap:7px}.metric{padding:13px;min-height:115px}.metric strong{font-size:34px}.footer{flex-wrap:wrap}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation-duration:.01ms!important;scroll-behavior:auto!important}}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="topnav">
  <div class="brand">◉ &nbsp; VETSCAN <b>AI</b></div>
  <nav class="navlinks">
    <a href="#project">Project</a><a href="#workflow">Workflow</a><a href="#results">Results</a><a href="#workspace">Image workspace</a><a href="#about">About</a>
    <a class="navcta" href="https://canine-tumor-detection-6crvpv.v2.appdeploy.ai/" target="_blank">Live prototype ↗</a>
  </nav>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<section class="hero">
 <div>
  <p class="eyebrow">Veterinary AI / Computer vision / 2026</p>
  <p class="byline">An independent project by Danjuma Muhibbah Yunusa</p>
  <h1>Seeing the cell.<br><em>Supporting the</em><br>clinical eye.</h1>
  <p class="intro">Exploring how computer vision can help identify tumour-cell patterns in canine cytology images — connecting veterinary pathology with practical artificial intelligence.</p>
  <div class="hero-actions"><a class="action primary" href="#project">Explore the project ↘</a><a class="action secondary" href="#workflow">View the workflow</a></div>
  <div class="hero-index"><span>01 / PROJECT PORTFOLIO</span><span>CANINE CYTOLOGY CELL DETECTION</span></div>
 </div>
 <div class="visual"><div class="gridlines"></div><span class="visual-label">FIG. 01 / YOLO OBJECT DETECTION</span><div class="orbit"></div><div class="orbit inner"></div><div class="nucleus"><i></i><i></i><i></i></div><span class="scan s1">01 &nbsp; HISTIOCYTOMA</span><span class="scan s2">02 &nbsp; MAST CELL</span><span class="scan s3">03 &nbsp; TVT</span><div class="visual-foot"><span>CYTOLOGY IMAGE ANALYSIS</span><span>VETSCAN / AI</span></div></div>
</section>
<div class="ticker">VETERINARY PATHOLOGY　✳　PYTHON　✳　JUPYTER NOTEBOOK　✳　YOLO　✳　COMPUTER VISION　✳　ONNX</div>
""", unsafe_allow_html=True)

st.markdown("""
<section id="project" class="section">
 <div class="section-head">
  <div><p class="eyebrow">01 — The project</p><h2>From cytology images<br>to <em>computer vision.</em></h2></div>
  <div class="copy"><p class="lead">VetScan AI is a canine tumour-cell detection prototype built around an object-detection workflow trained to locate four tumour-cell categories in cytology images.</p><p>Developed from a veterinary medicine perspective, the project brings together Python, deep learning and cytological pattern recognition. It explores how an image-analysis workflow might support the review of cytology samples while keeping interpretation and clinical decisions with the veterinary professional.</p><p>The work is a technical learning and research prototype. It does not establish diagnostic accuracy or replace cytological examination, clinical context or histopathological confirmation where indicated.</p></div>
 </div>
 <div class="classgrid">
  <article class="classcard"><small>01 / TARGET CLASS</small><div class="cell"><i></i></div><h3>Histiocytoma</h3><p>Canine round-cell tumour</p></article>
  <article class="classcard"><small>02 / TARGET CLASS</small><div class="cell c2"><i></i></div><h3>Lymphoma</h3><p>Lymphoid cell neoplasia</p></article>
  <article class="classcard"><small>03 / TARGET CLASS</small><div class="cell c3"><i></i></div><h3>Mast cell tumour</h3><p>Mast-cell tumour category</p></article>
  <article class="classcard"><small>04 / TARGET CLASS</small><div class="cell c4"><i></i></div><h3>TVT</h3><p>Transmissible venereal tumour</p></article>
 </div>
</section>
""", unsafe_allow_html=True)

st.markdown("""
<section id="workflow" class="workflow"><div class="workflow-inner workflow-grid">
 <div><p class="eyebrow">02 — The workflow</p><h2>A model trained<br>to <em>locate patterns.</em></h2><p class="workflow-intro">The original workflow was developed and documented in Jupyter Notebook using Python and the Ultralytics YOLO framework. The steps below describe the project pipeline at a high level.</p></div>
 <div class="steps">
  <article class="step"><b>01</b><div><h3>Image dataset and annotations</h3><p>Canine cytology images were organised into training, validation and test splits. Bounding-box annotations provide the localisation targets required for object detection.</p></div></article>
  <article class="step"><b>02</b><div><h3>Model configuration and training</h3><p>The YOLO workflow used 640-pixel images, a batch size of 8 and the AdamW optimiser, with 50 configured training epochs.</p></div></article>
  <article class="step"><b>03</b><div><h3>Validation and performance review</h3><p>Saved validation metrics were reviewed as an initial model snapshot. Reproducible evaluation, class-wise analysis and testing on independent data remain important next steps.</p></div></article>
  <article class="step"><b>04</b><div><h3>Model export and prototype interface</h3><p>The trained model was exported to ONNX for deployment exploration. The separate prototype interface demonstrates the intended image-upload and detection experience.</p></div></article>
 </div>
 <div class="codebox"><div class="codehead"><span>NOTEBOOK / INFERENCE WORKFLOW</span><span>PYTHON</span></div><pre><code>from ultralytics import YOLO

# Load the trained object-detection model
model = YOLO("weights/best.pt")

# Run inference on a cytology image
results = model.predict(
    source="sample_images/example_cytology.jpg",
    conf=0.25,
    save=True
)

# Review annotated detections
for result in results:
    display(result.plot())</code></pre><div class="codefoot"><span>ILLUSTRATIVE INFERENCE SNIPPET</span><span>ULTRALYTICS / PYTHON</span></div></div>
</div></section>
""", unsafe_allow_html=True)

st.markdown("""
<section id="results" class="section">
 <div class="results-grid">
  <div><p class="eyebrow">03 — Recorded experiment</p><h2>What the saved run<br><em>reported.</em></h2><p class="copy">The figures shown here are a historical snapshot transcribed from the project's saved training output. They are included for transparency, not as independently verified evidence of clinical performance.</p></div>
  <div>
   <div class="metrics">
    <article class="metric"><span>PRECISION</span><strong>77.8%</strong></article>
    <article class="metric"><span>RECALL</span><strong>86.5%</strong></article>
    <article class="metric feature"><span>mAP @ 0.50</span><strong>90.0%</strong></article>
    <article class="metric"><span>mAP @ 0.50:0.95</span><strong>59.1%</strong></article>
   </div>
   <div class="snapshot"><h3>EXPERIMENT SNAPSHOT</h3>
    <div class="snaprow"><span>Training images</span><b>821</b></div><div class="snaprow"><span>Validation images</span><b>132</b></div><div class="snaprow"><span>Validation instances</span><b>4,769</b></div><div class="snaprow"><span>Configured epochs</span><b>50</b></div><div class="snaprow"><span>Image size</span><b>640 × 640</b></div><div class="snaprow"><span>Framework</span><b>Ultralytics YOLO</b></div>
   </div>
  </div>
 </div>
 <p class="note">Interpretation note: these values have not been independently reproduced for this portfolio. Aggregate metrics alone do not show performance for each tumour category. Per-class precision and recall, confusion analysis, external validation on data from different sources, assessment of annotation quality and review by qualified veterinary pathologists are needed before drawing conclusions about diagnostic usefulness.</p>
</section>
""", unsafe_allow_html=True)

st.markdown("""
<section class="dataset"><div class="dataset-inner">
 <div><p class="eyebrow">Dataset & reproducibility</p><h2>Transparent about<br><em>what comes next.</em></h2></div>
 <div><p>The project's dataset configuration identifies the Roboflow Tumor Detection project, version 13, under a CC BY 4.0 licence, with training, validation and test splits. Dataset composition and annotation decisions influence what a model can learn and how well it may generalise.</p><a class="textlink" href="https://universe.roboflow.com/tumor-images/tumor-detection-t3gwn/dataset/13" target="_blank">View dataset source ↗</a>
 <ul><li>Document dataset provenance, inclusion criteria and annotation definitions.</li><li>Re-run the training and validation pipeline to confirm reproducibility.</li><li>Report per-class metrics and inspect false-positive and false-negative cases.</li><li>Evaluate on an independent dataset that was not used during model development.</li><li>Seek review from qualified veterinary pathologists before any clinical interpretation.</li></ul></div>
</div></section>
""", unsafe_allow_html=True)

st.markdown('<section id="workspace" class="section"><p class="eyebrow">04 — Image workspace</p><h2>Inspect an image.<br><em>Keep interpretation grounded.</em></h2><p class="copy">This portfolio workspace lets you upload and view a cytology image. It is a preview only: model inference is not connected in this Streamlit page, so no tumour class, bounding box or confidence score will be generated here.</p></section>', unsafe_allow_html=True)
st.markdown('<div class="workspace"><p><b>IMAGE PREVIEW</b> &nbsp; / &nbsp; JPG or PNG</p>', unsafe_allow_html=True)
uploaded = st.file_uploader("Choose a cytology image to preview", type=["png", "jpg", "jpeg"], label_visibility="collapsed")
if uploaded is not None:
    try:
        image = Image.open(uploaded).convert("RGB")
        st.image(image, caption="Uploaded cytology image — preview only", use_container_width=True)
        st.info("Preview only. No AI prediction or diagnostic interpretation has been produced.")
    except Exception:
        st.error("The selected file could not be opened as an image. Please try a JPG or PNG file.")
else:
    st.caption("Your selected image will appear here after upload. Images are not analysed by this page.")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<section id="about" class="section aboutgrid">
 <div class="monogram">D<span>.</span> M<span>.</span> Y<span>.</span></div>
 <div><p class="eyebrow">05 — About the developer</p><h2>Veterinary medicine<br>meets <em>emerging AI.</em></h2>
  <p class="lead">I'm Danjuma Muhibbah Yunusa, a Doctor of Veterinary Medicine graduate of the University of Abuja, Nigeria.</p>
  <p>My interests sit at the intersection of veterinary pathology, infectious diseases, diagnostics and artificial intelligence. My veterinary training has shaped my interest in how disease processes are recognised and interpreted. Through VetScan AI, I am developing practical experience in Python, machine learning and computer vision while exploring how computational tools may contribute to veterinary diagnostic workflows.</p>
  <p>This project represents an independent learning effort: translating a veterinary problem into a defined computer-vision task, working with an annotated image dataset, training an object-detection model, reviewing its recorded outputs and considering what further validation would be needed for responsible use.</p>
  <div class="tags"><span>VETERINARY PATHOLOGY</span><span>PYTHON</span><span>JUPYTER NOTEBOOK</span><span>ULTRALYTICS YOLO</span><span>COMPUTER VISION</span><span>ONNX</span></div>
  <a class="textlink" href="mailto:muhibbahdanjuma@gmail.com">Contact me ↗</a>
 </div>
</section>
<section class="cta"><div><p class="eyebrow">Explore the separate prototype</p><h2>See the project<br><em>in action.</em></h2><p>Open the deployed prototype to explore its image-upload and detection interface.</p></div><a href="https://canine-tumor-detection-6crvpv.v2.appdeploy.ai/" target="_blank">Launch live prototype ↗</a></section>
<div class="footer"><span>VETSCAN AI / INDEPENDENT PROJECT / 2026</span><span>DANJUMA MUHIBBAH YUNUSA</span><a href="#top" style="color:inherit">BACK TO TOP ↑</a></div>
<div class="disclaimer">RESEARCH & EDUCATIONAL PROJECT ONLY — NOT A DIAGNOSTIC DEVICE OR SUBSTITUTE FOR VETERINARY CLINICAL JUDGEMENT.</div>
""", unsafe_allow_html=True)
