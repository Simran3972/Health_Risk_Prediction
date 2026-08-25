# 🏥 Health Risk Prediction System

A machine learning web app that predicts whether a person is **Healthy** or at **High Health Risk**, based on personal, lifestyle, and medical information. Built with Streamlit and a Random Forest classifier trained on the NovaGen health dataset.

## How it works

Users fill in a patient profile (age, BMI, blood pressure, lifestyle habits, medical history, etc.) and the app returns a prediction with a confidence score, plus personalized lifestyle recommendations based on the inputs.

## Model

Five classifiers were trained and compared in `novagen.ipynb`. Since missing a genuinely at-risk patient (a false negative) is more costly than a false alarm, **recall** was used as the primary selection metric rather than accuracy.

| Model                | Recall | Accuracy |
|-----------------------|:------:|:--------:|
| Logistic Regression   | 82.8%  | 81.4%    |
| KNN                    | 88.3%  | 88.3%    |
| **Random Forest**     | **95.8%** | **93.8%** |
| Gradient Boosting      | 94.9%  | 93.0%    |
| Voting Classifier      | 93.0%  | 91.6%    |

**Random Forest** was selected as the deployed model, trained on 9,549 samples with 22 features.

## Project structure

```
Health_Risk_Prediction/
├── app.py                  # Streamlit web app
├── novagen.ipynb            # Data exploration, model training, and comparison
├── novagen_dataset.csv       # Training dataset (9,549 rows)
├── health_model.pkl          # Trained Random Forest model
├── scaler.pkl                 # StandardScaler used during model comparison (not used by the deployed Random Forest, kept for reference)
├── requirements.txt
└── README.md
```

## Setup

1. Clone the repository and navigate into the project folder.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the app:
   ```
   streamlit run app.py
   ```

## Notes

- Input ranges in the app are constrained to match the training data distribution, so predictions stay within the range the model was actually trained on.
- `scaler.pkl` is a leftover artifact from comparing scale-sensitive models (Logistic Regression, KNN) during development. The deployed Random Forest was trained on unscaled data, so the scaler isn't used in `app.py`.

## Developed by

**Simran Bhardwaj**
MCA, NIT Kurukshetra