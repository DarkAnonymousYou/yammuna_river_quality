# Yamuna River Water Quality Predictor

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-lightgrey)
![Model](https://img.shields.io/badge/Model-Random%20Forest-brightgreen)
![Accuracy](https://img.shields.io/badge/Accuracy-99.28%25-success)

## Overview
This project provides a machine learning web application to classify the water quality of the Yamuna River. It uses a Random Forest Classifier trained on chemical and biological parameters (pH, DO, BOD, COD, and Coliform levels) to determine the water quality grade. The system includes a web interface for inputting data and dynamically generating an exportable quality report.

## Application Screenshots

### Home Page
![Home Page](static/images/front1.png)

### Model Details
![Model Details](static/images/model_details.png)

### Parameters
![Parameters Used](static/images/parameter_use.png)

### Prediction Input Form
![Input Form](static/images/form.png)

### Generated Report
![Prediction Report](static/images/report.png)

## Model Performance

The application uses a Random Forest model (`yamuna_final.py`), which yielded an overall testing accuracy of **99.28%**. 

### Classification Report
```text
               precision    recall  f1-score   support

           3       1.00      1.00      1.00        26
           4       1.00      0.99      1.00       103
           5       0.92      1.00      0.96        11

    accuracy                           0.99       140
   macro avg       0.97      1.00      0.98       140
weighted avg       0.99      0.99      0.99       140
```

### Confusion Matrix
```text
 [[ 26   0   0]
 [  0 102   1]
 [  0   0  11]]
```

### ROC Curve
![ROC Curve](docs/rf_roc_curve_multiclass.png)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
cd "water quality predict"
```

2. Create and activate a virtual environment:
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. Install the dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Start the Flask server:
```bash
python app.py
```
Access the application by navigating to `http://127.0.0.1:5000` in your browser.

## Project Structure

```text
.
├── app.py                  # Flask application entry point
├── final_model1.pkl        # Serialized Random Forest model
├── requirements.txt        # Project dependencies
├── models/                 
│   └── yamuna_final.py     # Model training script
├── data/                 
│   └── yamuna.csv          # Training dataset
├── docs/                 
│   └── rf_roc_curve_multiclass.png
├── templates/
│   └── index.html          # Web interface
└── static/
    ├── css/style.css       # Frontend styling
    ├── js/main.js          # Client-side logic
    └── images/             # Screenshot assets
```
