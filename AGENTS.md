# Repository Overview

## Project Description
- What this project does: The MTG League Tracker is a web application designed to manage Magic: The Gathering leagues, tracking players, matches, and league information.
- Main purpose and goals: To provide a digital platform for managing MTG league data including leagues, players, and matches with a responsive frontend and Python Quart backend.
- Key technologies used: Python Quart (backend), React/Vite (frontend), SQLAlchemy ORM, and environment variable management.

## Architecture Overview
- High-level architecture: The application follows a layered architecture with separate components for backend (Quart), data access (SQLAlchemy), and frontend (React).
- Main components and their relationships: 
  - Backend: up web server in app.py that loads environment variables and initializes database context
  - Data Layer: SQLAlchemy models defined in data/datacontext.py with Context class managing database connections
  - Frontend: React application in client directory using Vite build tool with routing via React Router DOM
- Data flow and system interactions: 
  - Environment configuration drives database connection (CONNECTION_STRING)
  - Quart backend serves API endpoints and handles database operations
  - React frontend provides user interface with navigation between leagues, players, matches, and settings

## Directory Structure
- Important directories and their purposes:
  - `client/`: Frontend directory containing React application, Vite configuration, and build tools
  - `data/`: Data access layer with SQLAlchemy models and database context management
  - `controllers/`: Controller layer (currently empty, ready for implementation)
  - `services/`: Business logic layer (currently empty, ready for implementation)
- Key files and configuration:
  - `app.py`: Main Quart application entry point
  - `data/datacontext.py`: Database context and models definition
  - `development.env` / `prod.env`: Environment variable configurations
- Entry points and main modules:
  - Backend: `app.py` (Quart app entry)
  - Frontend: `client/src/main.jsx` (React app entry point)

## Development Workflow
- How to build/run the project:
  - Backend: Run `quart run --app app.py` to start Quart server
  - Frontend: Navigate to `client/` directory and run `npm run dev` for development server
- Testing approach: No explicit testing framework mentioned, but structure suggests using standard Python unit tests and React testing libraries
- Development environment setup:
  - Install Python dependencies via pip (based on existing .venv)
  - Install Node.js dependencies in client directory with `npm install`
- Lint and format commands:
  - Frontend: `npm run lint` for ESLint checking
  - Backend: Standard Python linting tools would be used (not explicitly configured)
- Style guides:
  - Always favor asynchronous programming unless it makes more sense (security/performace/etc) to use a synchronous approach or explicitly instructed.
  - Assume any secrets or hardcoded strings will be .env configurations. If one is added during a task, remind me to update the proper .env file.
  - Never erase old code unless explicitly instructed. Always ensure backwards compatibility with existing classes and functions when changing files
  - Always alert me of any dependencies (npm or pip packages) that need to be installed after a task.
  - Don't mock anything unless there are no other options or explicitly asked
  - Python:
    - When adding new code, add classes to the proper folder (or update an existing file if a sensible one exists. For example, code for handling user requests should go in  controllers/users_controller.py and its business logic should go in services/user_service.py) and dependency inject them into app.py, unless otherwise instructed
  - React:
    - Create components for every UI element more complex than displaying simple text.
      - Each component should have a component folder in client/src/components. That folder should contain the component and its scoped CSS file
    - Use components to construct Pages. Pages go in client/src/pages and should only contain the component file.
    - Any hooks, services, helpers, etc should be created as accessible self-contained modules in the proper folder in client/src