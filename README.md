# To-Do List API & Frontend

A feature-rich and developer-friendly To-Do list application built with Python, FastAPI, and MongoDB. This project showcases a modern RESTful API with a decoupled frontend, demonstrating best practices in API design, database integration, and project structure. It's a perfect example of a scalable and maintainable microservice.

## Why This Project?

 this project demonstrates:

*   **Strong Python & FastAPI Skills:** Proficiency in building robust and high-performance APIs.
*   **Database competency:** Experience with NoSQL databases (MongoDB) and asynchronous drivers (`motor`).
*   **Modern Development Practices:** Understanding of environment-based configuration for security, RESTful API design, and clean code structure.
*   **Full-Stack Capability:** While the backend is the star, the simple HTML/JS frontend shows an understanding of the full development lifecycle.
*   **Clean and maintainable code:** The project is well-structured and easy to understand.

## Features

*   **Complete CRUD Operations:** Create, Read, Update, and Delete To-Do items.
*   **Asynchronous API:** Built with FastAPI for high performance and scalability.
*   **NoSQL Database:** Uses MongoDB with the `motor` driver for flexible data storage.
*   **RESTful by Design:** Follows REST principles for a clean and predictable API.
*   **Decoupled Frontend:** A simple HTML and vanilla JavaScript frontend that communicates with the API.
*   **Secure Configuration:** Uses a `.env` file for managing sensitive information like database credentials.

## Architectural Overview

The application is composed of:

*   **`main.py`**: The entry point of the FastAPI application.
*   **`routes.py`**: Defines all the API endpoints.
*   **`models.py`**: Contains the data models for the To-Do items.
*   **`database.py`**: Manages the connection to the MongoDB database.
*   **`static/index.html`**: The frontend for interacting with the API.
*   **`.env`**: For environment-specific configurations.

## Tech Stack

*   **Backend:** Python, FastAPI, Uvicorn
*   **Database:** MongoDB (with `motor`)
*   **Frontend:** HTML, CSS, JavaScript

## Getting Started

### Prerequisites

*   Python 3.8+
*   MongoDB
*   An editor like VS Code

### Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/kartheebanjd/todo-List.git
    cd todo-List
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a `.env` file in the root directory by copying the example:
    ```bash
    cp .env.example .env
    ```
    Now, edit the `.env` file with your MongoDB connection string and database name.

5.  **Run the application:**
    ```bash
    uvicorn main:app --reload
    ```
    The application will be running on `http://127.0.0.1:8000`.

## API Endpoints

The following endpoints are available:

*   `GET /api/todos`: Get all To-Do items.
*   `POST /api/todos`: Create a new To-Do item.
*   `GET /api/todos/{id}`: Get a specific To-Do item.
*   `PUT /api/todos/{id}`: Update a To-Do item.
*   `DELETE /api/todos/{id}`: Delete a To-Do item.

## Contributing

Contributions are welcome! Please feel free to submit a pull request.

## Author

Kartheeban JD 