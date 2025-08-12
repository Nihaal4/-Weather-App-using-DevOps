import requests
from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    if request.method == "POST":
        city = request.form["city"]
        # Using free wttr.in API for weather
        url = f"https://wttr.in/{city}?format=3"
        try:
            weather = requests.get(url).text
        except:
            weather = "Error fetching weather data."
    return render_template_string('''
        <h2>Weather App</h2>
        <form method="POST">
            <input name="city" placeholder="Enter city" required>
            <button type="submit">Get Weather</button>
        </form>
        {% if weather %}
            <p><strong>Result:</strong> {{weather}}</p>
        {% endif %}
    ''', weather=weather)

if __name__ == "__main__":
    app.run(debug=True)
