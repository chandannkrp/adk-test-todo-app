# FastAPI Todo App

A lightweight, robust FastAPI ToDo application with an in-memory list supporting complete CRUD operations (Create, List, Update, and Delete todos).

## 🚀 Features

- **Create**: Add tasks with title, description, and status.
- **List**: Retrieve tasks with an optional filter for completed status.
- **Retrieve**: Fetch details of a specific task by its ID.
- **Update**: Modify any fields (title, description, and completion status).
- **Delete**: Remove a task by its ID.
- **Swagger Documentation**: Interactive documentation built-in automatically.

## 🛠️ Requirements

- Python 3.8+
- FastAPI
- Uvicorn
- Pydantic

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/chandannkrp/adk-test-todo-app.git
   cd adk-test-todo-app
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   uvicorn app:app --reload --port 8001
   ```

4. **Access Swagger UI Docs:**
   Open [http://127.0.0.1:8001/docs](http://127.0.0.1:8001/docs) in your browser.

## 🧪 Running Tests

Run the test suite using `pytest`:
```bash
pytest
```
