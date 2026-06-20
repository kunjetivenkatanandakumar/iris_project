from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")

flower_names = [
    "Setosa",
    "Versicolor",
    "Virginica"
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    features = [
        float(request.form['sl']),
        float(request.form['sw']),
        float(request.form['pl']),
        float(request.form['pw'])
    ]

    prediction = model.predict([features])[0]

    result = flower_names[prediction]

    return render_template(
        'index.html',
        prediction_text=f'Flower is: {result}'
    )

if __name__ == "__main__":
    app.run(debug=True)