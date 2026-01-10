# Simple FastAPI To-Do List

A simple and efficient To-Do list application built with Python, FastAPI, and MongoDB. This project demonstrates basic CRUD (Create, Read, Update, Delete) operations and a RESTful API structure, making it a great example of a beginner-friendly microservice.

## Features

*   **Create, Read, Update, and Delete To-Do items:** All the essential functionalities for a task management application.
*   **FastAPI Backend:** A modern, fast (high-performance) web framework for building APIs with Python.
*   **MongoDB Integration:** Uses Motor, an asynchronous Python driver for MongoDB, to interact with a NoSQL database.
*   **Simple HTML Frontend:** A basic HTML interface to interact with the API.
*   **Environment-based Configuration:** Sensitive data like database connection strings are loaded from a `.env` file for better security.

## Tech Stack

*   **Backend:** Python, FastAPI, Uvicorn
*   **Database:** MongoDB (with the `motor` asynchronous driver)
*   **Frontend:** Basic HTML, and vanilla JavaScript.

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

*   Python 3.10+
*   MongoDB instance (local or cloud-hosted on a service like MongoDB Atlas)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd <repository-directory>
    ```

2.  **Create a virtual environment and activate it:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure your environment variables:**
    Create a file named `.env` in the root of the project and add your MongoDB connection details:
    ```
    MONGO_URL="mongodb://localhost:27017"
    MONGO_DBNAME="todo_db"
    ```

### Running the Application

Start the development server using Uvicorn:

```bash
uvicorn main:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

## API Endpoints

The following endpoints are available:

*   `GET /`: Serves the main HTML page.
*   `GET /todos`: Fetches all to-do items.
*   `POST /todos`: Creates a new to-do item.
    *   **Body:** `{ "name": "My new task" }`
*   `GET /todos/{id}`: Fetches a single to-do item by its ID.
*   `PUT /todos/{id}`: Updates a to-do item's name and completion status.
    *   **Body:** `{ "name": "Updated task name", "completed": true }`
*   `DELETE /todos/{id}`: Deletes a to-do item by its ID.


## Project Structure

```
.
├── .env             # Environment variables (needs to be created)
├── .gitignore       # Files to be ignored by Git
├── database.py      # MongoDB connection and database logic
├── main.py          # FastAPI application entry point
├── models.py        # Pydantic models for data validation
├── requirements.txt # Project dependencies
├── routes.py        # API routes and endpoint logic
└── static/
    └── index.html   # Frontend HTML file
```
