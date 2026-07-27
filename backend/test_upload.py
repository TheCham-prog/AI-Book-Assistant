import requests

url = "http://127.0.0.1:5000/upload"

files = {
    "pdf": open(r"C:\Users\Dell\Downloads\sample.pdf", "rb")
}

response = requests.post(url, files=files)

print(response.status_code)
print(response.text)