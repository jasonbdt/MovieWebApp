# MoviWeb App

MoviWeb App is a small full-stack web application for keeping track of favorite movies. It started out as a command-line movie tool and was rebuilt into a dynamic **Flask** web application backed by **SQLAlchemy** and the **OMDb API**. This project was built as part of the Masterschool web development curriculum.

Users can register on the site, pick their profile from a list, and manage a personal list of favorite movies. When a movie is added, its details (director, release year, poster) are fetched automatically from OMDb — all the user has to type is the title.

## Features

- Create a user profile and select it from a list of registered users
- View a user's personal list of favorite movies
- Add a movie by title — director, year and poster are fetched automatically from OMDb
- Update a movie's title
- Delete a movie from the list
- Responsive UI styled with Tailwind CSS v4

## Tech Stack

- **Backend:** Python 3.14+, Flask, Flask-SQLAlchemy, SQLite
- **Frontend:** Jinja2 templates, Tailwind CSS v4, vanilla JavaScript
- **External API:** [OMDb API](https://www.omdbapi.com/) for movie metadata
- **Tooling:** [uv](https://docs.astral.sh/uv/) for Python dependency management, npm for frontend tooling

## Project Structure

```
MovieWebApp/
├── app.py              # Flask routes and application setup
├── models.py           # SQLAlchemy models (User, Movie)
├── data_manager.py      # DataManager class: all database CRUD operations
├── data/
│   └── movies.db        # SQLite database (created automatically on first run)
├── static/
│   ├── input.scss       # Tailwind CSS entry point
│   ├── style.css        # Compiled stylesheet (generated, do not edit by hand)
│   └── img/              # Logo and other static assets
├── templates/
│   ├── base.html         # Shared layout (header, footer, delete modal)
│   ├── index.html        # User list + "add user" form
│   └── movies.html       # A user's movie list + add/update/delete forms
├── pyproject.toml       # Python dependencies (managed with uv)
└── package.json         # Frontend dependencies (managed with npm)
```

## Prerequisites

- Python 3.14 or later
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Node.js and npm
- The [Tailwind CSS CLI](https://tailwindcss.com/docs/installation/tailwind-cli) (`@tailwindcss/cli`), installed globally or as a dev dependency — used to compile `static/input.scss` into `static/style.css`
- A free [OMDb API key](https://www.omdbapi.com/apikey.aspx)

## Setup

1. **Clone the repository**

   ```bash
   git clone git@github.com:jasonbdt/MovieWebApp.git
   cd MovieWebApp
   ```

2. **Install Python dependencies**

   ```bash
   uv sync
   ```

3. **Install frontend dependencies**

   ```bash
   npm install
   ```

4. **Configure environment variables**

   Create a `.env` file in the project root:

   ```
   OMDB_API_KEY=your_omdb_api_key_here
   ```

5. **Build the stylesheet**

   ```bash
   tailwindcss -i static/input.scss -o static/style.css
   ```

   While working on the frontend, run it with `--watch` to rebuild automatically on changes:

   ```bash
   tailwindcss -i static/input.scss -o static/style.css --watch
   ```

## Running the App

```bash
uv run python app.py
```

On first run, the SQLite database (`data/movies.db`) is created automatically. The app is then available at:

```
http://localhost:5001
```

## Usage

1. Open the app and create a user via the form on the homepage.
2. Click a user's name to open their movie list.
3. Add a movie by typing its title — the app fetches the rest of the details from OMDb.
4. Update or delete a movie directly from the list.