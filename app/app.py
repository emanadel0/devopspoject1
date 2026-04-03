from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🚀 DevOps Project 1</h1>
    <p>Containerized Flask App — deployed on AWS EC2 via CI/CD</p>
    <p><b>Environment:</b> {}</p>
    """.format(os.getenv("APP_ENV", "development"))

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

