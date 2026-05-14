

# Recipe Picker App

A simple Python and SQLite terminal application that lets users browse, search, and filter recipes.

This project was created as a small programming sample to demonstrate basic Python structure, SQLite database usage, SQL queries, input handling, and command-line interaction.

## Project Overview

The Recipe Picker App stores recipe information in a local SQLite database. Users can view all recipes, search by recipe name, filter recipes by cuisine, filter by dietary type, filter by maximum prep time, and view full recipe details including ingredients and instructions.

## Features

- Creates and populates a SQLite recipe database
- Stores recipes, ingredients, and recipe ingredient relationships
- Uses a normalized database structure with multiple related tables
- Allows users to:
  - View all recipes
  - Search recipes by name
  - Filter recipes by cuisine
  - Filter recipes by dietary type
  - Filter recipes by maximum prep time
  - View recipe ingredients and instructions
- Uses parameterized SQL queries
- Runs from the command line

## Technologies Used

- Python 3
- SQLite
- Standard Python libraries:
  - `sqlite3`
  - `os`

No external packages are required.

## Project Structure

```text
recipe-picker/
│
├── setup_database.py
├── main.py
├── recipes.db
└── README.md
