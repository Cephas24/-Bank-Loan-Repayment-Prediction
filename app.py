import numpy as np
from flask import Flask, request, jsonify, render_template
import pickle

app = Flask(__name__)
model = pickle.load(open('logistic_model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict',methods=['POST'])
def predict():
    '''
    For rendering results on HTML GUI
    '''
    int_features = [int(x) for x in request.form.values()]
    final_features = [np.array(int_features)]
    prediction = model.predict(final_features)

    output = round(prediction[0], 2)
     # Traduire 0/1 en Oui / Non
    decision = "Approuvé ✅" if prediction == 1 else "Refusé ❌"

    return render_template('index.html', prediction_text=f"La décision finale pour votre prêt : {decision}")

    

if __name__ == "__main__":
    app.run(debug=True)