# Music Management CLI

A Python command-line application for managing a music collection. The application allows users to create, retrieve, update, and delete artists, albums, and songs using a PostgreSQL database.

## Overview

The main goal of this project is to practice Python application development, database management, SQLAlchemy ORM, and relational database concepts.

The application currently supports:

- **Artists:** Create, retrieve, update, and delete artists.
- **Albums:** Create, retrieve, update, and delete albums associated with artists.
- **Songs:** Create, retrieve, update, and delete songs associated with artists and albums.
- **Relationships:** Retrieve related information, such as an album's artist or a song's artist and album.

### Application workflow

The application follows this general workflow:

1. Create an artist.
2. Retrieve the artist's generated ID.
3. Create an album using that artist ID.
4. Retrieve the album's generated ID.
5. Create a song using the artist ID and album ID.

## Technologies

- **Python:** Application development.
- **PostgreSQL:** Relational database.
- **SQLAlchemy:** ORM and database interaction.
- **Psycopg:** PostgreSQL database driver.
- **python-dotenv:** Environment variable management.

## Project setup

### Requirements

Before running the application, make sure you have installed:

- Python 3.10 or newer
- PostgreSQL.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/DalexisValencia/Music
cd Music
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Use `.env.example` as a reference:

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/music_db
```

Replace the username, password, port, and database name with your local PostgreSQL configuration.

### 5. Create the database

Create a PostgreSQL database named `music_db`, or use another name and update your connection string accordingly.

The database schema must also be created before running the application. If the project currently uses SQLAlchemy's `Base.metadata.create_all(engine)`, that code can create the tables defined by your ORM models. Otherwise, follow the schema setup instructions implemented in the project.

### 6. Run the application

```bash
python main.py
```

## Database design

The application uses PostgreSQL as its relational database.

The database is organized around three main entities:

### artists

Stores information about music artists.

| Field | Description |
|---|---|
| `id` | Primary key; automatically generated identifier. |
| `name` | Artist's name. |
| `age` | Artist's age. |
| `country` | Artist's country. |
| `created_at` | Date where the record was created. |

### albums

Stores albums and associates each album with an artist.

| Field | Description |
|---|---|
| `id` | Primary key; automatically generated identifier. |
| `name` | Album name. |
| `artist_id` | Foreign key referencing the artist who created the album. |

### Songs

Stores songs and associates each song with an artist and an album.

| Field | Description |
|---|---|
| `id` | Primary key; automatically generated identifier. |
| `title` | Song title. |
| `id_artist` | Foreign key referencing the artist. |
| `id_album` | Foreign key referencing the album. |
| `url` | Song url. |


### Entity relationships

The main database relationships are:

- One artist can have multiple albums.
- One artist can have multiple songs.
- One album can contain multiple songs.
- Each album belongs to one artist.
- Each song references one artist and one album.

```text
ARTISTS
-------
id (PK)
name
   |
   | 1:N
   v
ALBUMS
------
id (PK)
name
artist_id (FK)
   |
   | 1:N
   v
SONGS
-----
id (PK)
title
id_artist (FK)
id_album (FK)
```

The application uses SQLAlchemy models to represent database tables and relationships, allowing the code to work with Python objects instead of writing every SQL query manually.

## Project structure

The application organizes its functionality into separate modules for artists, albums, songs, and database configuration.

Each module is responsible for its corresponding operations, helping keep the code organized and maintainable.

## Learning objectives

This project is part of my Python learning journey. Its main learning objectives include:

- Python fundamentals and object-oriented programming.
- CRUD operations.
- Relational database design.
- Primary keys and foreign keys.
- SQL queries and JOIN operations.
- SQLAlchemy ORM.
- Database relationships.
- Environment variables and dependency management.
- Git and GitHub workflows.

## Future improvements

- Improve input validation and error handling.
- Add automated tests.
- Improve database transaction management.
- Implement stronger data integrity rules.
- Improve the application architecture.
- Add database migrations with Alembic.
- Add more advanced search and filtering functionality.
- Add constraints to avoid a song belongs to another artist's album