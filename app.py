from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return open("index.html").read()

@app.route("/grade", methods=["POST"])
def grade():

    grade = int(request.form.get("grade"))

    if grade == 5:
        return "A'lo"
    elif grade == 4:
        return "Yaxshi"
    elif grade == 3:
        return "Qoniqarli"
    else:
        return "Yomon"

app.run(debug=True)
