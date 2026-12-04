from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route('/')
def index():
    # Ask the backend API for the status of every target server
    try:
        response = requests.get('http://backend:9500/status', timeout=15)
        server_status = response.json()
    except Exception:
        server_status = {"error": "Cannot connect to backend"}

    return render_template('index.html', server_status=server_status)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9500)
