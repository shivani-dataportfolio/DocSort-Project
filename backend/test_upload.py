import requests

files = {'file': open('test.txt', 'rb')}
r = requests.post('http://127.0.0.1:5000/upload', files=files)
print(r.status_code)
print(r.text)
