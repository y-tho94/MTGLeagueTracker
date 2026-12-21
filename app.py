from quart import Quart, request, jsonify, g
import jwt
import datetime
from functools import wraps
from quart_cors import cors
import os
import asyncio
from data.datacontext import Context
from dotenv import load_dotenv
from controllers.discord_auth_controller import DiscordAuthController
from controllers.jwt_auth_controller import JWTAuthController
from services.discord_service import DiscordService
from controllers.auth_controller import AuthController

# Load environment variables
isDebug = os.getenv("QUART_ENV") == "development"
if isDebug:
    load_dotenv("development.env")
    print("loaded dev settings")
else:
    load_dotenv("prod.env")
    print("loaded prod settings")

app = Quart(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret')
reactUrl = os.getenv("REACT_APP_BASE_URL")
# Apply CORS to all routes, including auth
app = cors(
    app,
    allow_origin=reactUrl,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept", "Origin"],
    allow_credentials=True
)
@app.after_request
async def add_cors_header(response):
    response.headers.setdefault("Access-Control-Allow-Origin", reactUrl)
    response.headers.setdefault("Access-Control-Allow-Credentials", "true")
    return response
# Set secret key for session handling
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key')

# Dependency Injection
ctx = Context()
discord_service = DiscordService(ctx)

# Start up and shut down behavior
@app.before_serving
async def startup():
    ctx.set_engine()
    #create tables on app load
    await ctx.create_tables()

@app.after_serving
async def shutdown():
    await ctx.engine.dispose()

# Register controller blueprints
_ = DiscordAuthController(app, discord_service)
_ = JWTAuthController(app)
_ = AuthController(app)

#Health check route
@app.route("/", methods=["GET"])
async def home():
    return "I'm alive", 200



#Serve the app
app.run(debug=isDebug)