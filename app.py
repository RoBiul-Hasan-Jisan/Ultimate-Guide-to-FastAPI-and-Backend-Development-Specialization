# Install libraries (run once if not installed)
# pip install gradio scikit-learn numpy

import numpy as np
import gradio as gr
from sklearn.linear_model import LinearRegression

# -----------------------------
# Step 1: Train the ML Model
# -----------------------------
X = np.array([[1], [2], [3], [4], [5]])   # Hours studied
y = np.array([40, 50, 60, 70, 80])        # Scores

model = LinearRegression()
model.fit(X, y)

# -----------------------------
# Step 2: Prediction Function
# -----------------------------
def predict_score(hours):
    prediction = model.predict([[hours]])
    return f"Predicted Score: {prediction[0]:.2f}"

# -----------------------------
# Step 3: Gradio Web Interface
# -----------------------------
interface = gr.Interface(
    fn=predict_score,
    inputs=gr.Number(label="Enter Study Hours"),
    outputs=gr.Textbox(label="Predicted Result"),
    title="Student Score Prediction System",
    description="This web app predicts exam score based on study hours using a Linear Regression model."
)

# -----------------------------
# Step 4: Launch App
# -----------------------------
interface.launch()
