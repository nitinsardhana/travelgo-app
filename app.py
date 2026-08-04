from flask import Flask, render_template
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

# ==============================
# Prometheus Metrics
# ==============================

REQUEST_COUNT = Counter(
    "travelgo_requests_total",
    "Total number of HTTP requests received"
)

REQUEST_LATENCY = Histogram(
    "travelgo_request_latency_seconds",
    "Time spent processing requests"
)

# ==============================
# Sample Data
# ==============================

destinations = [
    "Greece",
    "Switzerland",
    "Australia",
    "Andaman",
    "Goa"
]

# ==============================
# Routes
# ==============================

@app.route("/")
def home():
    REQUEST_COUNT.inc()

    start = time.time()

    response = render_template(
        "index.html",
        destinations=destinations
    )

    REQUEST_LATENCY.observe(time.time() - start)

    return response


@app.route("/health")
def health():
    REQUEST_COUNT.inc()

    return {
        "status": "UP"
    }


@app.route("/cpu")
def cpu():
    REQUEST_COUNT.inc()

    start = time.time()

    x = 0

    for i in range(300000000):
        x += i

    REQUEST_LATENCY.observe(time.time() - start)

    return {
        "message": "CPU load generated",
        "result": x
    }


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }


# ==============================
# Main
# ==============================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )