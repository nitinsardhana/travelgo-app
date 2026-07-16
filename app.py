from flask import Flask, render_template

app = Flask(__name__)

destinations = [
    "Greece",
    "Switzerland",
    "Australia",
    "Andaman",
    "Goa"
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        destinations=destinations
    )


@app.route("/health")
def health():
    return {
        "status": "UP"
    }


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )