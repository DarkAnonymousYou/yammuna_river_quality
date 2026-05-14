<div align="center">
  <h1>🌊 AquaPredict: Yamuna River Water Quality Predictor</h1>
  <p><strong>A Real-Time, Machine Learning-Powered Web Application for Water Quality Classification</strong></p>
  
  ![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
  ![Flask](https://img.shields.io/badge/Flask-Web%20Framework-lightgrey)
  ![Machine Learning](https://img.shields.io/badge/Model-Random%20Forest-brightgreen)
  ![Accuracy](https://img.shields.io/badge/Accuracy-99.28%25-success)
</div>

<br/>

## 📖 Overview
**AquaPredict** is an advanced, fully interactive web application designed to predict and classify the water quality of the Yamuna River. By leveraging complex biological and chemical parameter data—such as pH, Dissolved Oxygen (DO), BOD, COD, and Coliform levels—the system utilizes a highly optimized **Random Forest Classifier** to assign real-time water quality grades. 

The frontend is built with a stunning, professional glassmorphism UI, featuring AJAX-driven asynchronous reporting, reload-free predictions, and a fully exportable PDF Report Card system.

---

## 💻 Interactive UI Showcase

Our application features a modern, real-time responsive interface designed for both desktop and mobile users. 

### 🏠 Home Page
The primary landing page featuring the fluid animated background and core navigation.
> ![Home Page](static/images/front1.png)

### 🧠 Model Details Section
Explaining the complex architecture and underlying algorithms powering the prediction engine.
> ![Model Details](static/images/model_details.png)

### 🔬 Parameter Utilization
A breakdown of the biological and chemical parameters (pH, DO, BOD, etc.) evaluated by the system.
> ![Parameters Used](static/images/parameter_use.png)

### 📝 Prediction Form
The interactive, glassmorphism form where users input water testing data for real-time evaluation.
> ![Input Form](static/images/form.png)

### 📄 Official Report Card (Backend Output)
The dynamically generated, shareable, and PDF-downloadable report card generated seamlessly via AJAX without reloading the page.
> ![Prediction Report](static/images/report.png)

---

## ⚙️ Model Architecture & Performance

The core prediction engine operates on a meticulously trained **Random Forest Classifier** (`yamuna_final.py`), which outperformed traditional Artificial Neural Networks in handling non-linear chemical parameters.

### 🏆 Verified Evaluation Metrics

**Overall Model Accuracy:** `99.28%`

#### Classification Report:
```text
               precision    recall  f1-score   support

           3       1.00      1.00      1.00        26
           4       1.00      0.99      1.00       103
           5       0.92      1.00      0.96        11

    accuracy                           0.99       140
   macro avg       0.97      1.00      0.98       140
weighted avg       0.99      0.99      0.99       140
```

#### Confusion Matrix:
```text
 [[ 26   0   0]
 [  0 102   1]
 [  0   0  11]]
```

#### Multi-class ROC Curve:
The ROC curve plotting True Positive Rates against False Positive Rates demonstrates near-perfect classification capabilities across all grades.
> ![ROC Curve](docs/rf_roc_curve_multiclass.png)

---

## 🚀 Installation & Usage

Follow these steps to run the AquaPredict web application locally on your machine.

**1. Clone the repository:**
```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
cd "water quality predict"
```

**2. Set up a Virtual Environment (Recommended):**
```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install Dependencies:**
*(Ensure you have Flask, Pandas, Scikit-Learn, and Matplotlib installed)*
```bash
pip install -r requirements.txt
```

**4. Run the Web Application:**
```bash
python app.py
```
**5. Access the Platform:**
Open your web browser and navigate to: `http://127.0.0.1:5000`

---

## 📂 Project Structure

```text
📁 water quality predict/
│
├── 📄 app.py                  # Main Flask Web Server
├── 📄 final_model1.pkl        # Serialized, pre-trained Random Forest model
├── 📄 requirements.txt        # Python dependency list
│
├── 📁 models/                 
│   └── 📄 yamuna_final.py     # Main ML Training & Evaluation script
│
├── 📁 data/                 
│   └── 📄 yamuna.csv          # Cleaned Yamuna River evaluation dataset
│
├── 📁 docs/                 
│   └── 📄 rf_roc_curve_multiclass.png  # Generated evaluation graphs
│
├── 📁 templates/
│   └── 📄 index.html          # Frontend HTML Structure
│
└── 📁 static/
    ├── 📁 css/
    │   └── 📄 style.css       # Core styling, glassmorphism, responsive UI
    ├── 📁 js/
    │   └── 📄 main.js         # AJAX Fetch API, Slider, and PDF logic
    └── 📁 images/             # UI Screenshot directory
```

---
<div align="center">
  <i>Built with Python, Flask, and Advanced UI CSS.</i>
</div>
