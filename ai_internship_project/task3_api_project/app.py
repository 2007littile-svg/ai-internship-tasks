from flask import Flask, request, jsonify
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

# Create Flask App
app = Flask(__name__)

# Load Dataset
iris = load_iris()

X = iris.data
y = iris.target

# Train Model
model = RandomForestClassifier()

model.fit(X, y)

# Home Route
@app.route('/')
def home():

    return "ML API Running Successfully"


# Prediction Route
@app.route('/predict', methods=['POST'])
def predict():

    # Get JSON Data
    data = request.get_json()

    # Extract Features
    features = data['features']

    # Predict
    prediction = model.predict([features])

    # Return Result
    return jsonify({
        "prediction": int(prediction[0])
    })


# Run Server
if __name__ == '__main__':

    app.run(debug=True)