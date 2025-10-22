# 🏠 Bangalore Real Estate Price Prediction


A full-stack web application that predicts real-estate prices in Bangalore, India, based on key features. This project uses a machine learning model trained on historical data, served via a Flask REST API, and consumed by a simple, clean web interface.

<br>

## ✨ Demo

![Demo GIF or Screenshot of the App](https://i.imgur.com/v82F2gB.png) 
*(**Note:** This is a placeholder image. Replace this with a screenshot or GIF of your `client/app.html` running.)*

<br>

## 🚀 Features

* **📈 Price Prediction:** Estimates the price (in Lakhs) of a property based on:
    * Total Square Feet
    * Number of Bathrooms
    * Number of Bedrooms (BHK)
    * Location
* **🤖 ML Model:** A Linear Regression model trained on a cleaned and feature-engineered dataset.
* **📡 REST API:** A Flask backend serves the model and location data via API endpoints.
* **💻 Web Interface:** A simple HTML/CSS/JS frontend for user interaction.
* **🧹 Data Processing:** The model training notebook (`model/Real-State-Price-ML.ipynb`) demonstrates a complete data science pipeline, including:
    * Data loading and initial cleaning.
    * Handling non-numeric values (e.g., "1000 - 1200 sqft").
    * Feature engineering (e.g., creating `price_per_sqft`).
    * Extensive outlier detection and removal based on domain knowledge (e.g., bathroom-to-BHK ratio, sqft-per-BHK).
    * One-Hot Encoding for location features.

<br>

## 🛠️ Technology Stack

* **Machine Learning:** Scikit-learn, Pandas, NumPy
* **Backend:** Flask
* **Frontend:** HTML, CSS, JavaScript (with jQuery)
* **Data Science:** Jupyter Notebook

<br>

## 🏃‍♂️ How to Run

Follow these steps to get the project running locally.

### 1. Prerequisites
* [Git](https://git-scm.com/)
* [Python 3.x](https://www.python.org/downloads/)
* `pip` (Python package installer)

### 2. Clone the Repository
```bash
git clone [https://github.com/armanamreliya/real-state-price-ml.git](https://github.com/armanamreliya/real-state-price-ml.git)
cd real-state-price-ml
