import requests

files = [
    ('file', ('Finance.txt', open('uploads/Finance.txt', 'rb'), 'text/plain'))
]
r = requests.post('http://127.0.0.1:5000/upload', files=files)
print(r.status_code)
print('Response text starts below:')
print(r.text)
