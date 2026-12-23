# ETL Pipeline

A Python ETL pipeline that extracts product and user data from the Fake Store API, transforms the data with pandas, and loads it into PostgreSQL tables.

## Features

- Extracts products from `https://fakestoreapi.com/products`
- Extracts users from `https://fakestoreapi.com/users`
- Removes duplicate and incomplete records
- Converts product prices to numeric values
- Flattens nested product ratings
- Flattens nested user names and addresses
- Normalizes usernames and email addresses
- Replaces the `products` and `users` tables in PostgreSQL

## Requirements

- Python 3.9 or later
- PostgreSQL
- Internet access to the Fake Store API
- Python packages:
  - pandas
  - requests
  - SQLAlchemy
  - psycopg2-binary
  - python-dotenv

## Project Structure

```text
etl/
├── main.py
├── etl_folder/
│   ├── database.py
│   ├── extract.py
│   ├── load.py
│   └── transform.py
└── README.md
```

## Setup

From the project root, create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
pip install pandas requests SQLAlchemy psycopg2-binary python-dotenv
```

Create a PostgreSQL database, then create a `.env` file in the project root:

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=your_password
DB_NAME=your_database
```

Do not commit the `.env` file or real database credentials.

## Run the Pipeline

```powershell
python main.py
```

The pipeline prints progress and reports successful completion after loading both tables.

## What Happens

1. `extract.py` sends HTTP GET requests to the Fake Store API.
2. `transform.py` converts the JSON responses into cleaned pandas DataFrames.
3. `database.py` creates a SQLAlchemy PostgreSQL engine from environment variables.
4. `load.py` replaces the `products` and `users` PostgreSQL tables.

## Data Loaded

### `products`

- Removes duplicate rows by `id`
- Removes rows with missing `id`, `title`, `price`, or `category`
- Trims title and category whitespace
- Converts `price` to a numeric value
- Converts the nested `rating` object into `rating_rate` and `rating_count`

### `users`

- Removes duplicate rows by `id`
- Removes rows with missing `id`, `username`, or `email`
- Trims username whitespace
- Converts email addresses to lowercase
- Removes the password field
- Converts `name` into `first_name` and `last_name`
- Converts `address` geolocation fields into `latitude` and `longitude`

## Notes

- Both destination tables are replaced on every run with `if_exists="replace"`.
- Existing data in `products` or `users` is not preserved.
- The pipeline requires access to a running PostgreSQL server and valid database credentials.
