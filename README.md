# NoteSite - Simple Note Taking Web Application

NoteSite is a Flask-based web application for managing personal notes. It provides a simple API to create, read, update, and delete notes, with a minimal frontend served through HTML templates.

## Features

    - View all notes
    - Add new notes with title, category, and content
    - Edit existing notes
    - Delete notes
    - Notes data is stored in a local JSON file (`data.json`)

## Getting Started

### Prerequisites

    - Python 3.x
    - Flask (`pip install Flask`)

### Running the Application

    1. Clone the repository or copy the project files.

    2. Install Flask if not already installed:

    ```
    pip install Flask
    ```

    3. Run the Flask application:

    ```
    python app.py
    ```

    4. Open your browser and navigate to `http://localhost:5000` to access the homepage.

## API Endpoints

    - `GET /notes`  
    Retrieves the list of all notes in JSON format.

    - `POST /notes`  
    Creates a new note. Requires JSON payload with `title`, `kategori`, and `content` fields.

    - `POST /notes-change/<id>`  
    Edits the note with the specified ID. Requires JSON payload with updated `title`, `kategori`, and `content`.

    - `DELETE /notes/<id>`  
    Deletes the note with the specified ID.

## Data Storage

    Notes are stored locally in the `data.json` file as a JSON array. Each note has an `id`, `kategori` (category), `title`, and `content`.