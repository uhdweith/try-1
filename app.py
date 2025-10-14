from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"

@app.route("/wellness", methods=["POST"])
def wellness():
    data = request.get_json(force=True)
    wellness_data = data.get("wellness_data", data)

    prompt = (
        f"Given this person's wellness data: {wellness_data}. "
        "Write a one-line summary and a short display pattern for LEDs/vibration."
    )

    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": prompt}],
        "stream": False
    }

    r = requests.post(DEEPSEEK_URL, headers=headers, json=body, timeout=15)
    if r.status_code != 200:
        return jsonify({"error": r.text}), r.status_code

    ai_text = r.json()["choices"][0]["message"]["content"]
    return jsonify({"ai_message": ai_text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
