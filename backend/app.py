from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to CareerPilot AI!",
        "status": "Backend is running successfully",
        "project": "AI Career Guidance Platform"
    })
@app.route("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "CareerPilot AI",
        "version": "1.0.0"
    })
if __name__ == "__main__":
    app.run(debug=True)