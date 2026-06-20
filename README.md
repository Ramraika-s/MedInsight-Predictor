# 🩺 MedInsight Predictor (v2.0 Enterprise)

**MedInsight Predictor** is a highly secure, privacy-first, full-stack machine learning diagnostic web application. It handles multi-disease diagnostic screening, provides advanced local explainable AI (XAI) mapping, and performs offline clinical text summarization using state-of-the-art language models.

By running entirely on local hardware, MedInsight Predictor completely mitigates data privacy, compliance, and security risks associated with cloud-based healthcare AI APIs. Patient vitals and diagnostic data never leave your local machine.

---

## ✨ Enterprise-Grade Features

- **🔒 100% Offline Processing:** Total data privacy. No public cloud LLMs or external database APIs are used during inference.
- **🛡️ Clinical Safety & Validation:** Features strict biological boundary validation (`validators.py`) to prevent impossible inputs (e.g., negative blood pressure) from polluting the inference engine, coupled with dynamic UI safety toggles.
- **📈 Calibrated Probabilities:** Machine learning pipelines use `CalibratedClassifierCV` (Isotonic/Sigmoid) to ensure that the outputted risk percentages are statistically valid probabilities, rather than just raw model margins.
- **⚕️ Recall-First F2 Optimization:** To minimize false negatives in a clinical setting, all probability thresholds are dynamically tuned per-model during 5-fold cross-validation by maximizing the F2 Score.
- **🧠 Local LLM Clinical Summaries:** Uses the heavily optimized `Phi-3.1-mini-4k-instruct` GGUF model via `llama-cpp-python` (with structured JSON generation and fallback pipelines) to instantly generate clinical assessments of the diagnostic results.
- **📊 Explainable AI (XAI) Dashboard:** Integrated `SHAP` plots (Waterfall, Force, and Summary Bar plots) show precisely how a patient's biomarkers influenced the model's prediction. The TreeExplainer dynamically unwraps cross-validated base estimators to ensure absolute SHAP accuracy.
- **📄 Offline PDF Reports:** Instant generation of beautifully formatted clinical reports utilizing `FPDF2`. Reports automatically translate raw numerical inputs back into highly readable clinical text and embed SHAP visual insights.
- **🔄 Session History & Scenarios:** Features a local ring buffer to store recent diagnostic runs and a side-by-side clinical scenario comparison tool.

---

## 🦠 Supported Diagnostic Tracks

The system features 5 distinct diagnostic models:
1. **Cardiovascular Disease** (Random Forest)
2. **Diabetes** (XGBoost)
3. **Chronic Kidney Disease** (Random Forest)
4. **Liver Disease** (Random Forest)
5. **Breast Cancer** (XGBoost)

---

## 🏗️ Technology Stack

- **Frontend & UI:** Streamlit (v1.40+ compatible, completely responsive layout)
- **Machine Learning Pipeline:** `scikit-learn`, `xgboost`, `joblib`
- **Explainability:** `shap`, `matplotlib` (Memory-leak patched)
- **Large Language Model (LLM):** `llama-cpp-python`
- **Report Generation:** `fpdf2`
- **Data Manipulation:** `pandas`, `numpy`

---

## 🗄️ Datasets

The automated training pipelines assume these 5 datasets are downloaded as standard CSV files and stored locally. **You must rename the CSV files** as listed below and place them in the `/data/` directory.

1. **Cardiovascular Disease** (`heart.csv`): [Heart Disease Dataset](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset)
2. **Diabetes** (`diabetes.csv`): [Pima Indians Diabetes Database](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database)
3. **Chronic Kidney Disease** (`kidney.csv`): [CKDisease Dataset](https://www.kaggle.com/datasets/mansoordaku/ckdisease)
4. **Liver Disease** (`liver.csv`): [Indian Liver Patient Records](https://www.kaggle.com/datasets/uciml/indian-liver-patient-records)
5. **Breast Cancer** (`breast_cancer.csv`): [Breast Cancer Wisconsin Data](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data)

---

## 🤖 Language Model

To facilitate offline clinical summarization, MedInsight Predictor targets the lightweight and highly capable **Phi-3.1-mini-4k-instruct**. 

- **Model URL:** [Phi-3.1-mini-4k-instruct-GGUF (Bartowski)](https://huggingface.co/bartowski/Phi-3.1-mini-4k-instruct-GGUF)
- **Required File:** Download the `Phi-3.1-mini-4k-instruct-Q5_K_L.gguf` file and place it inside the `/llm_models/` directory.

---

## 🚀 Getting Started (Step-by-Step Guide)

Follow these instructions to seamlessly build and run the application.

### 1. Clone & Environment Setup
First, ensure you are in the root directory of the application:
```bash
cd "MedInsight Predictor"
```
*(Optional but recommended)* Create and activate a Python virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Linux/Mac
```

### 2. Install Dependencies
Install all required libraries using the provided requirements file:
```bash
pip install -r requirements.txt
```

> **Hardware Acceleration for LLM (Optional but highly recommended):** 
> To drastically speed up the clinical summarizer, you can compile `llama-cpp-python` to use your GPU.
> 
> *For NVIDIA GPUs (CUDA):*
> ```bash
> CMAKE_ARGS="-DGGML_CUDA=on" pip install --upgrade --force-reinstall llama-cpp-python --no-cache-dir
> ```
> *For Apple Silicon (Metal):*
> ```bash
> CMAKE_ARGS="-DGGML_METAL=on" pip install --upgrade --force-reinstall llama-cpp-python --no-cache-dir
> ```
> *For AMD GPUs on Linux (Vulkan):*
> ```bash
> # First ensure you have Vulkan tools installed (e.g., sudo dnf install vulkan-tools vulkan-loader-devel mesa-vulkan-drivers)
> CMAKE_ARGS="-DGGML_VULKAN=on" pip install --upgrade --force-reinstall llama-cpp-python --no-cache-dir
> ```
> 
> **Note on Offloading:** Ensure that `"n_gpu_layers": -1` is set in the `LLM_CONFIG` dictionary located in `config.py`. This instructs the `engine/llm_summarizer.py` script to offload all model layers to the GPU. *(Note: This is already configured by default in this repository).*

### 3. Prepare the Data & LLM
1. Ensure the `/data/` folder exists and contains the 5 properly named CSV files (`heart.csv`, `diabetes.csv`, `kidney.csv`, `liver.csv`, `breast_cancer.csv`).
2. Ensure the `/llm_models/` folder contains the downloaded `Phi-3.1-mini-4k-instruct-Q5_K_L.gguf` model file.

### 4. Train the Models
Before starting the interface, you must run the automated training orchestrator. This script reads the offline datasets, applies the Recall-First parameters via cross-validation, calibrates the output probabilities, trains the models, and serializes the objects into the `/models/` directory.

```bash
python training/train_all.py
```
*Wait for the script to finish. You will see a `TRAINING SUMMARY` console output confirming Recall, F2, F1, and AUC scores.*

### 5. Launch the Application
Start the interactive Streamlit dashboard using the provided shell script:
```bash
./run.sh
```
*Alternatively, you can run:*
```bash
streamlit run app/streamlit_app.py
```

The MedInsight Predictor interface will automatically launch in your default web browser at `http://localhost:8501`.

---

## 📁 Project Structure

```text
MedInsight Predictor/
├── app/
│   ├── pages/                   # Disease-specific Streamlit interfaces
│   │   ├── 1_Cardiovascular.py
│   │   ├── 2_Diabetes.py
│   │   ├── 3_Kidney.py
│   │   ├── 4_Liver.py
│   │   └── 5_Breast_Cancer.py
│   ├── core_logic.py            # Orchestrator for the ML -> SHAP -> LLM pipeline
│   ├── streamlit_app.py         # Main entry point for the UI
│   └── ui_components.py         # Reusable UI cards and rendering tools
├── data/                        # Local storage for CSV datasets
├── engine/
│   ├── explainer.py             # SHAP integration and model unwrapping
│   ├── llm_summarizer.py        # llama-cpp-python integration & JSON structuring
│   ├── predictor.py             # Inference pipeline & input scaling
│   ├── report_generator.py      # FPDF2 clinical reporting
│   └── validators.py            # Clinical boundary safety logic
├── llm_models/                  # GGUF models storage
├── models/                      # Serialized ML models and scalers (Generated)
├── training/
│   └── train_all.py             # Master training orchestrator
├── config.py                    # Master configuration file (Hyperparameters, Paths)
├── requirements.txt             # Python dependencies
└── run.sh                       # Application launcher
```

---
*Disclaimer: MedInsight Predictor is designed for educational, research, and demonstrative purposes. It is not intended to be a substitute for professional medical advice, diagnosis, or treatment.*
