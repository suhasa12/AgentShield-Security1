# AgentShield - Main Flask Application

from flask import Flask, jsonify
from flask_cors import CORS

from backend.routes.agent_routes import agent_bp
from backend.database.db import initialize_database

app = Flask(__name__)
CORS(app)

# Initialize database
initialize_database()

# Register agent API routes
app.register_blueprint(agent_bp, url_prefix="/api")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "project": "AgentShield",
        "message": "AI Agent Security Backend is running!",
        "status": "Active"
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)