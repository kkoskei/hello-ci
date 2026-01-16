from flask import Flask
import socket
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def hello():
    hostname = socket.gethostname()
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"""
    <h1>Hello from Koskei</h1>
    <p><b>Hostname:</b> {hostname}</p>
    <p><b>Time now is:</b> {current_time}</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

