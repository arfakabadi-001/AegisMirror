from flask import Flask, request, jsonify, render_template
from detector import detect_intrusion
from mirror_fs import list_files, read_file
from intelligence import get_attacker_ip
from database import init_db, log_attack
from report import generate_report

app = Flask(__name__)

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    data = generate_report()
    return render_template("dashboard.html", data=data)

@app.route("/command", methods=["POST"])
def command():

    data = request.json
    command = data.get("command")

    ip = get_attacker_ip()

    intrusion = detect_intrusion(command)

    log_attack(ip, command, intrusion)
    if command == "ls":
        return jsonify({"files": list_files()})

    if command.startswith("cat"):
        file = command.split(" ")[1]
        return jsonify({"content": read_file(file)})

    return jsonify({
        "response": "command executed",
        "intrusion_detected": intrusion
    })

if __name__ == "__main__":
    app.run(debug=True)