
# 🌱 Smart Agriculture – Crop Recommendation System

## Project Description
The Smart Agriculture Crop Recommendation System uses Machine Learning to recommend suitable crops based on soil nutrients and weather conditions.

## Objectives
- Analyse soil nutrient values.
- Use weather information.
- Predict a suitable crop using Machine Learning.
- Help users understand crop recommendations.

## Technologies Used
- Python
- Machine Learning
- Random Forest Classifier
- Streamlit
- NumPy
- Pandas
- Scikit-learn

## Dataset
The dataset contains 2,200 records and 22 different crop categories.

Input features:
- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

## Model Accuracy
The trained Random Forest model achieved approximately **99.32% test accuracy** on the test split.

## How to Run
1. Install the required libraries:
   `pip install -r requirements.txt`
2. Run the application:
   `streamlit run app.py`

## Conclusion
This project demonstrates how Machine Learning can be used to recommend crops based on soil and weather data.
