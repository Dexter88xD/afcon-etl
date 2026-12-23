# AFCON 2025 ETL Pipeline

An end-to-end Extract, Transform, Load (ETL) pipeline for processing Africa Cup of Nations 2025 football match data from CSV into PostgreSQL.

Built as a personal data engineering project to practise modular pipeline design, data transformation, relational databases, idempotent upserts and transaction management.

## Overview

The pipeline processes a dataset containing 52 football matches through three stages:

- **Extract:** Read raw match data from a CSV file using pandas.
- **Transform:** Parse match dates, derive temporal attributes, handle missing values and remove duplicate records.
- **Load:** Store the transformed data in PostgreSQL using parameterised SQL queries and conflict-aware upserts.

## Data Flow

```mermaid
flowchart LR
    A[CSV Dataset] --> B[Extract]
    B --> C[Transform]
    C --> D[Load]
    D --> E[(PostgreSQL)]
```

## Technology Stack

| Technology | Purpose                                   |
| ---------- | ----------------------------------------- |
| Python     | Pipeline implementation and orchestration |
| pandas     | Data extraction and transformation        |
| PostgreSQL | Relational data storage                   |
| psycopg2   | PostgreSQL database connectivity          |
| SQL        | Data insertion, updates and verification  |

## Project Structure

```text
afcon-etl/
├── afcon_etl/
│   ├── main.py
│   ├── extract/
│   │   ├── __init__.py
│   │   └── extract.py
│   ├── transform/
│   │   ├── __init__.py
│   │   └── transform.py
│   └── load/
│       ├── __init__.py
│       └── load.py
├── data/
│   └── afcon-2025-MoroccoStandardTime.csv
├── sql/
│   └── schema.sql
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11 or later
- PostgreSQL
- pip
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Dexter88xD/afcon-etl.git
cd afcon-etl
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python3 -m pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Ensure PostgreSQL is running and that a dedicated database and application role exist.

For a fresh local PostgreSQL installation on Linux, connect as the database administrator:

```bash
sudo -u postgres psql
```

Create the application role:

```sql
CREATE ROLE afcon_user LOGIN;
```

Set its password interactively:

```sql
\password afcon_user
```

Create the database:

```sql
CREATE DATABASE afcon_db OWNER afcon_user;
```

Exit PostgreSQL:

```sql
\q
```

Skip these steps if you already have an appropriate database and application role.

### 5. Configure Environment Variables

Create a local configuration file:

```bash
cp .env.example .env
```

Update `.env` with your PostgreSQL connection details:

```dotenv
DB_NAME=afcon_db
DB_USER=afcon_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

Load the environment variables using a Bash-compatible shell:

```bash
set -a
source .env
set +a
```

The `.env` file is excluded from version control. Never commit actual database credentials.

### 6. Initialise the Database Schema

```bash
psql -h "$DB_HOST" -p "$DB_PORT" \
     -U "$DB_USER" -d "$DB_NAME" -W \
     -v ON_ERROR_STOP=1 -f sql/schema.sql
```

The schema defines the `matches` table, including a primary key on `match_number`.

## Usage

Run the pipeline from the repository root:

```bash
python3 afcon_etl/main.py
```

Expected output:

```text
Data extracted successfully!
Data transformed successfully!
Data loaded successfully! 52 records verified.
```

Running the pipeline multiple times does not create duplicate match identifiers. Existing records are updated using PostgreSQL's `ON CONFLICT` clause.

## Implementation

### Extraction

The extraction module:

- Resolves the CSV file path independently of the current working directory.
- Reads the dataset into a pandas DataFrame.
- Displays a preview, dataset shape and column names.

### Transformation

The transformation module:

- Parses match dates using the specified date format.
- Extracts year, month, day and time attributes.
- Removes the original date column.
- Handles missing values and removes duplicate rows.

### Loading

The loading module:

- Reads database credentials from environment variables.
- Executes parameterised SQL queries.
- Uses `INSERT ... ON CONFLICT DO UPDATE` for repeatable executions.
- Verifies the table row count before committing the transaction.
- Rolls back uncommitted changes when an error occurs.
- Closes database cursors and connections.

### Orchestration

The entry point, `main.py`, coordinates the extraction, transformation and loading stages sequentially.

Exceptions are handled centrally, and the pipeline returns:

| Exit Code | Meaning                         |
| --------- | ------------------------------- |
| `0`       | Pipeline completed successfully |
| `1`       | Pipeline execution failed       |

## Verification

### Successful Execution

```bash
python3 afcon_etl/main.py
echo $?
```

Expected exit code: `0`.

### Database Connection Failure

```bash
DB_NAME=nonexistent_db python3 afcon_etl/main.py
echo $?
```

Expected exit code: `1`.

### Repeatable Execution

Execute the pipeline twice:

```bash
python3 afcon_etl/main.py
python3 afcon_etl/main.py
```

Verify the number of records in PostgreSQL:

```sql
SELECT COUNT(*) FROM matches;
```

Expected result for the supplied dataset: 52 records.

The current row-count verification assumes that the `matches` table is dedicated to this dataset.

## Future Improvements

- Add explicit data quality and schema validation.
- Improve record-level verification.
- Introduce automated unit and integration tests.
- Replace print statements with structured logging.
- Support incremental data ingestion.
- Introduce pipeline scheduling and monitoring.

## Author

**Soulaiman Hamdan**

- [GitHub](https://github.com/Dexter88xD)
- [LinkedIn](https://www.linkedin.com/in/soulaiman-hamdan-471643175/)
- [Portfolio](https://soulaiman-hamdan.vercel.app/)
