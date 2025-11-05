from flask import Flask, render_template, request
import pickle
import numpy as np

# load saved model and scaler (type classifier)
model = pickle.load(open("wine_type_model.pkl", "rb"))
scaler = pickle.load(open("wine_type_scaler.pkl", "rb"))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    # order MUST match the form fields below
    fields = [
        "fixed_acidity","volatile_acidity","citric_acid","residual_sugar",
        "chlorides","free_sulfur_dioxide","total_sulfur_dioxide","density",
        "pH","sulphates","alcohol","quality"
    ]
    values = [float(request.form.get(k)) for k in fields]
    arr = np.array(values).reshape(1, -1)

    # scale + predict
    arr_sc = scaler.transform(arr)
    pred = model.predict(arr_sc)[0]     # 1 = white, 0 = red
    label = "White Wine 🍷" if pred == 1 else "Red Wine 🍷"

    return render_template("index.html", prediction_text=label)

if __name__ == "__main__":
    app.run(debug=True)
