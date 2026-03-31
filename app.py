from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(_name_)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    features = [float(x) for x in request.form.values()]
    final_features = [np.array(features)]
    prediction = model.predict(final_features)

    return render_template("index.html", prediction_text="Predicted Sales = {}".format(prediction[0]))

if _name_ == "_main_":
    app.run(debug=True)
