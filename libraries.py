import requests
import os

url = input("Please enter image URL: ")
fileName = input("Save the image as: ")

folder = "Fetched_Images"
os.makedirs(folder, exist_ok=True)
filePath = os.path.join(folder, fileName)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()

    with open(filePath, "wb") as f:
        f.write(response.content)

    print(f"Image successfully downloaded as {fileName}!")

except requests.exceptions.RequestException as e:
    print(f"error downloading the file: {e}")
