from fastapi import FastAPI
import joblib
import numpy as np

model = joblib.load('app/model.joblib')

class_names = np.array(['setosa', 'versicolor', 'virginica'])

app = FastAPI()

@app.get('/')
def reed_root():
    return {'message': 'Iris model API'}

@app.post('/predict')
def predict(data: dict):
    """
    Predict the class of the input data using the trained model.
    Args:
        data (dict): A dictionary containing the input features with key 'features'
                     as a list or array-like object.
    Returns:
        dict: A dictionary with key 'predicted_class' containing the predicted
              class name as a string.
    Example:
        \>>> result = predict({'features': [1.0, 2.5, 3.2]})
        >>> print(result)
        {'predicted_class': 'class_name'}
    """

    features = np.array([data['features']]).reshape(1, -1)
    prediction = model.predict(features)
    class_name = class_names[prediction][0]
    return {'predicted_class': class_name}