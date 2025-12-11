import requests
from flask import Flask, render_template_string

app = Flask(__name__)

OPEN_METEO_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=59.94&longitude=30.31&current=temperature_2m"
)

TEMPLATE = """
<!doctype html>
<html lang="ru">
<head>
    <meta charset="utf-8">
    <title>Погода в Санкт-Петербурге</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .card { max-width: 400px; padding: 20px; border: 1px solid #ccc;
                border-radius: 8px; }
        .temp { font-size: 2em; margin-top: 10px; }
        .error { color: red; }
    </style>
</head>
<body>
    <div class="card">
        <h1>Погода в Санкт-Петербурге</h1>
        {% if error %}
            <p class="error">Ошибка получения данных: {{ error }}</p>
        {% else %}
            <p>Текущая температура:</p>
            <div class="temp">{{ temp }} {{ unit }}</div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    try:
        resp = requests.get(OPEN_METEO_URL, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        temp = data["current"]["temperature_2m"]
        unit = data["current_units"]["temperature_2m"]
        return render_template_string(TEMPLATE, temp=temp, unit=unit, error=None)
    except Exception as e:
        return render_template_string(TEMPLATE, temp=None, unit=None, error=str(e)), 500


@app.route("/health")
def health():
    return "OK", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)