# Task Manager API

A FastAPI-based web application for managing tasks. It allows users to create, view, update, and delete tasks through a RESTful API. The application uses PostgreSQL as a database and supports running automated tests inside Docker.
___

## Features

* RESTful API built with FastAPI
* CRUD operations for task and user management
* Secure token-based authentication using JWT
* PostgreSQL database with persistent storage
* Automated testing with pytest before application startup
* Dockerized setup for easy deployment and development
* Environment configuration using .env file
___

## Tech Stack

* Python 3.12
* FastAPI
* SQLAlchemy
* PostgreSQL 15
* Pytest
* Docker and Docker Compose
* Uvicorn
___

## Getting Started
1. Clone the repository
```
git clone https://github.com/andremalille/task_manager.git
cd TaskManager
```

2. Create and configure the environment file
cp .env.example .env

Ensure the file contains:

```
# Application Settings
ENVIRONMENT=development
SECRET_KEY=your-super-secret-key-change-this-in-production

# Database Settings
DATABASE_URL=postgresql://user:password@db:5432/task_manager_db

# First Admin User (created automatically on startup)
FIRST_ADMIN_USERNAME=admin
FIRST_ADMIN_EMAIL=admin@example.com
FIRST_ADMIN_PASSWORD=admin123
```

3. Start the project using Docker
```
docker compose up --build
```

Once startup completes, the API will be available at:
```
http://localhost:8000

http://localhost:8000/docs
 (Swagger UI)
```

Running Tests Manually
```
docker compose run --rm tests
```
4. Stopping and Cleaning Up

Stop containers:
```
docker compose down
```

Stop and remove database volumes:
```
docker compose down -v
```