
# Google Cloud Demo Day 2026 - Conference Site

A Flask-based informational website for a 1-day technical conference about Google Cloud Technologies.

## Features

-   **Schedule View**: Complete list of talks, speakers, and events.
-   **Search**: Filter events by title, speaker, or category.
-   **Responsive Design**: Works on desktop and mobile.
-   **Google Cloud Theme**: Clean, professional styling.

## Prerequisites

-   Python 3.8+
-   Flask

## Setup and Running

1.  **Clone or Download** the project code.
2.  **Navigate** to the `conference_site` directory.
    ```bash
    cd conference_site
    ```
3.  **Install Flask** (if not already installed).
    ```bash
    pip install flask
    ```
4.  **Run the Application**.
    ```bash
    python app.py
    ```
5.  **Open in Browser**.
    Go to `http://127.0.0.1:5000` to view the site.

## Project Structure

-   `app.py`: Main Flask application handling routes and logic.
-   `data.py`: Dummy data for the conference schedule.
-   `templates/`: HTML templates (Jinja2).
    -   `index.html`: Main page.
    -   `partials/event_list.html`: Partial template for search results.
-   `static/`: Static assets.
    -   `style.css`: Stylesheet.
    -   `script.js`: Client-side search logic.

## Customization

-   To modify the schedule, edit `data.py`.
-   To change styles, edit `static/style.css`.
