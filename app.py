from flask import Flask
import os
from dotenv import load_dotenv
from data.datacontext import Context

isDebug = bool(os.getenv("FLASK_DEBUG") == "1")
env_file = f"prod.env"
if isDebug:
    env_file = f"development.env"

print(env_file)
load_dotenv(dotenv_path=env_file)
print('starting...')

app = Flask(__name__)
context = Context()

@app.route("/", methods=["GET"])
def home():
    return "I'm alive", 200

if __name__ == "__main__":
    app.run(debug=isDebug)