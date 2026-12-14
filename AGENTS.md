# Repository Overview

## Project Description
- What this project does: The MTG League Tracker is a web application designed to manage Magic: The Gathering leagues, tracking players, matches, and league information.
- Main purpose and goals: To provide a digital platform for managing MTG league data including leagues, players, and matches with a responsive frontend and Python Flask backend.
- Key technologies used: Python Flask (backend), React/Vite (frontend), SQLAlchemy ORM, and environment variable management.

## Architecture Overview
- High-level architecture: The application follows a layered architecture with separate components for backend (Flask), data access (SQLAlchemy), and frontend (React).
- Main components and their relationships: 
  - Backend: Flask web server in app.py that loads environment variables and initializes database context
  - Data Layer: SQLAlchemy models defined in data/datacontext.py with Context class managing database connections
  - Frontend: React application in client directory using Vite build tool with routing via React Router DOM
- Data flow and system interactions: 
  - Environment configuration drives database connection (CONNECTION_STRING)
  - Flask backend serves API endpoints and handles database operations
  - React frontend provides user interface with navigation between leagues, players, matches, and settings

## Directory Structure
- Important directories and their purposes:
  - `client/`: Frontend directory containing React application, Vite configuration, and build tools
  - `data/`: Data access layer with SQLAlchemy models and database context management
  - `controllers/`: Controller layer (currently empty, ready for implementation)
  - `services/`: Business logic layer (currently empty, ready for implementation)
- Key files and configuration:
  - `app.py`: Main Flask application entry point
  - `data/datacontext.py`: Database context and models definition
  - `development.env` / `prod.env`: Environment variable configurations
- Entry points and main modules:
  - Backend: `app.py` (Flask app entry)
  - Frontend: `client/src/main.jsx` (React app entry point)

## Development Workflow
- How to build/run the project:
  - Backend: Run `python app.py` to start Flask server
  - Frontend: Navigate to `client/` directory and run `npm run dev` for development server
- Testing approach: No explicit testing framework mentioned, but structure suggests using standard Python unit tests and React testing libraries
- Development environment setup:
  - Install Python dependencies via pip (based on existing .venv)
  - Install Node.js dependencies in client directory with `npm install`
- Lint and format commands:
  - Frontend: `npm run lint` for ESLint checking
  - Backend: Standard Python linting tools would be used (not explicitly configured)