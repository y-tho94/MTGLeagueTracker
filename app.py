from quart import Quart, request, jsonify, g
import jwt
import datetime
from functools import wraps
from quart_cors import cors
import os
import asyncio
from data.datacontext import Context
from dotenv import load_dotenv
from services.discord_service import DiscordService
from services.league_service import LeagueService
from controllers.auth_controller import AuthController
from controllers.leagues_controller import LeaguesController
from logging.config import dictConfig

# Load environment variables
isDebug = os.getenv("QUART_ENV") == "development"
if isDebug:
    load_dotenv("development.env")
    print("loaded dev settings")
else:
    load_dotenv("prod.env")
    print("loaded prod settings")

# Configure logging
dictConfig({
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {
            "format": "[%(asctime)s] %(levelname)s in %(module)s: %(message)s",
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "stream": "ext://sys.stdout",
            "formatter": "default",
        },
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "filename": "app.log",
            "maxBytes": 10485760,  # 10MB
            "backupCount": 5,
            "formatter": "default",
        },
    },
    "root": {
        "level": "INFO",
        "handlers": ["console", "file"],
    },
})


# Initialize Quart app
app = Quart(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret')
reactUrl = os.getenv("REACT_APP_BASE_URL")
logger = app.logger

# Apply CORS to all routes, including auth
app = cors(
    app,
    allow_origin=reactUrl,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept", "Origin"],
    allow_credentials=True
)
# Set secret key for session handling
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key')

# Dependency Injection
ctx = Context()
discord_service = DiscordService(ctx, logger)
league_service = LeagueService(ctx, logger)

# Start up and shut down behavior
@app.before_serving
async def startup():
    ctx.set_engine()
    # Create tables on app load
    try:
        await ctx.create_tables()
        logger.info("Tables created successfully.")
    except Exception as e:
        logger.error(f"Failed to create tables: {e}")
        raise

@app.after_serving
async def shutdown():
    try:
        await ctx.engine.dispose()
        logger.info("Database engine disposed successfully.")
    except Exception as e:
        logger.error(f"Error disposing database engine: {e}")

# Middleware for session management
@app.before_request
async def before_request():
    g.db_session = ctx.async_session_factory()

@app.teardown_request
async def teardown_request(exc):
    if hasattr(g, 'db_session'):
        try:
            await g.db_session.close()
        except Exception as e:
            logger.error(f"Error closing database session: {e}")

# Register controller blueprints
LeaguesController(app, league_service)
AuthController(app, discord_service)

# Health check route
@app.route("/", methods=["GET"])
async def home():
    try:
        async with ctx.async_session_factory() as session:
            async with session.begin():
                await session.close()
                pass
        return "I'm alive and connected to the database", 200
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        return f"Error: {str(e)}", 500



#Serve the app
app.run(debug=isDebug)