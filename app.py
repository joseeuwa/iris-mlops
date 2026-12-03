from math import isfinite

from flask import Flask, jsonify, request
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

app = Flask(__name__)
APP_VERSION = "1.1"
iris = load_iris()
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500))
model.fit(iris.data, iris.target)


@app.get("/")
def home():
    return jsonify(app="Iris species classifier", version=APP_VERSION,
                   prediction_endpoint="POST /predict", feature_order=list(iris.feature_names))


@app.post("/predict")
def predict():
    payload = request.get_json(silent=True)
    features = payload.get("features") if isinstance(payload, dict) else None
    if not isinstance(features, list) or len(features) != 4:
        return jsonify(error="Send four positive numeric features in centimeters."), 400
    try:
        valid = all(type(value) in (int, float) and isfinite(value) and value > 0
                    for value in features)
    except OverflowError:
        valid = False
    if not valid:
        return jsonify(error="Send four positive finite numeric features in centimeters."), 400
    label = model.predict([features])[0]
    return jsonify(species=str(iris.target_names[label]), version=APP_VERSION)
