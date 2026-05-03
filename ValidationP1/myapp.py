import requests
import json

URL = "http://127.0.0.1:8000/stucreate/"

data = {
    'name' :'Sonam',
    'roll' : 101,
    'city' : 'Ranchi'

}

json_data = json.dumps(data)

headers = {'Content-Type': 'application/json'}
r = requests.post(url = URL, data = json_data, headers = headers)

if r.status_code == 200:
    data = r.json()
    print(data)
else:
    print(f"Error: {r.status_code}")
    print(r.text)