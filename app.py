from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import time

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

current_value = 0

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on("connect")
def handle_connect():
    emit("update_value", {"value": current_value})

@socketio.on("update")
def update(data):
    global current_value
    #time.sleep(2)  # (a) Simule un délai du serveur de 2 secondes
    current_value = data["value"]
    #time.sleep(2)  # (b) Simule un délai du serveur de 2 secondes
    print("Valeur actuelle:", current_value)
    emit("update_value", {"value": current_value}, broadcast=True)

if __name__ == "__main__":
    socketio.run(app)
