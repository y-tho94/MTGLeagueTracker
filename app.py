from flask import Flask
import os
import yaml
import json
from dotenv import load_dotenv
from flask_cors import CORS
# Load environment variables
load_dotenv()
if os.getenv("FLASK_DEBUG") == "1":
    load_dotenv("development.env")
else:
    load_dotenv("prod.env")
app = Flask(__name__)
# Set secret key for session handling
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key')
CORS(app, resources={r"/api/*": {"origins": "http://localhost:5173"}}, supports_credentials=True)
from services.discord_service import get_discord_oauth_url, exchange_code_for_token
from controllers.discord_auth_controller import bp as discord_bp
app.register_blueprint(discord_bp)
@app.route("/", methods=["GET"])
def home():
    return "I'm alive", 200
if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG") == "1")