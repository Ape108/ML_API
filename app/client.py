import json
import requests

data = [[5.1, 3.5, 1.4, 0.2],
        [6.2, 3.4, 5.4, 2.3],
        [5.9, 3.0, 4.2, 1.5],
        [4.7, 3.2, 1.3, 0.2],
        [5.6, 2.8, 4.9, 2.0],
        [6.3, 3.3, 6.0, 2.5],
        [5.0, 3.6, 1.4, 0.2],]

url = 'http://0.0.0.0:8000/predict/'

predictions = []
for record in data:
    payload = {'features': record}
    payload = json.dumps(payload)
    response = requests.post(url, data=payload)
    predictions.append(response.json()['predicted_class'])

print(predictions)