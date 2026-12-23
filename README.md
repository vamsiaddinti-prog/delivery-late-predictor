# 🚚 Delivery Late Predictor

A Machine Learning project that predicts whether a delivery will be **Late** or **On Time** based on distance and remaining delivery time.

## Project Overview

This application uses supervised Machine Learning and a Logistic Regression model to predict delivery delays.

Users can enter:
- **Distance:** Delivery distance in kilometres.
- **Time Left:** Remaining delivery time in minutes.

The application predicts the delivery status and displays the probability of being late.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Joblib
- Streamlit

## Machine Learning Workflow

1. Dataset collection
2. Data exploration and preprocessing
3. Feature selection
4. Train-test splitting
5. Feature scaling using StandardScaler
6. Model training using Logistic Regression
7. Model evaluation
8. Model and scaler serialization using Joblib
9. Web application development using Streamlit

## Project Structure

```text
Delivery-Late-Predictor/
├── app.py
├── delivery_late_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/vamsiaddinti-prog/delivery-late-predictor.git
cd delivery-late-predictor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Model Output

The application displays:
- Predicted delivery status: Late or On Time.
- Probability of the delivery being late.

## Author

**Vamsi Addinti**

GitHub: [vamsiaddinti-prog](https://github.com/vamsiaddinti-prog)

---

*Built as a hands-on Machine Learning project.*