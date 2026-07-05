from flask import Flask, render_template, request
import numpy as np
import pickle
app = Flask(__name__)
with open("model/model.pkl", "rb") as file :
    model = pickle.load(file)
with open("model/scalar.pkl", "rb") as file :
    scaler = pickle.load(file)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/predict", methods = ["POST"])
def predict() :
    v1 = float(request.form["v1"])
    v2 = float(request.form["v2"])
    v3 = float(request.form["v3"])
    v4 = float(request.form["v4"])
    v5 = float(request.form["v5"])
    v6 = float(request.form["v6"])
    v7 = float(request.form["v7"])
    v8 = float(request.form["v8"])
    v9 = float(request.form["v9"])
    v10 = float(request.form["v10"])
    v11 = float(request.form["v11"])
    v12 = float(request.form["v12"])
    v13 = float(request.form["v13"])
    v14 = float(request.form["v14"])
    v15 = float(request.form["v15"])
    v16 = float(request.form["v16"])
    v17 = float(request.form["v17"])
    v18 = float(request.form["v18"])
    v19 = float(request.form["v19"])
    v20 = float(request.form["v20"])
    v21 = float(request.form["v21"])
    v22 = float(request.form["v22"])
    v23 = float(request.form["v23"])
    v24 = float(request.form["v24"])
    v25 = float(request.form["v25"])
    v26 = float(request.form["v26"])
    v27 = float(request.form["v27"])
    v28 = float(request.form["v28"])
    amount = float(request.form["Amount"])
    data = np.array([[v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16,
                       v17, v18, v19, v20, v21, v22, v23, v24, v25, v26, v27, v28, ]])
    data = scaler.transform(data)
    prediction = model.predict(data)[0]
    if prediction == 1 :
        result = "fraud detected"
    else :
        result = "fraud not detected"
    return render_template("result.html", result=result)
if __name__ == "__main__":
    app.run(debug=True)