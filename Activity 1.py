import requests

api_url = "https://router.huggingface.co"

headers = {
    "Authorization": "Bearer YOUR_REAL_HUGGINGFACE_API_KEY"
}

text = "I love this movie! It was fantasic."

response = requests.post(api_url, headers=headers, json={"inputs": text})

if response.status_code == 200:
    result = response.json()
    label = result[0][0]['label']
    score = result[0][0]['score']

    print("Sentiment:", label)
    print("Confidence:", round(score, 4))
else:
    print("Error:", response.status_code)
    print(response.text)
