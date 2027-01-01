# SQLCheck CLI

**A lightweight SQL validation and formatting tool built with Python.**

SQLCheck CLI helps developers identify common SQL mistakes and improve query readability before execution. It provides basic safety checks for destructive operations, syntax hygiene validation, and automatic SQL formatting through a simple command-line interface.

## Features

- **Destructive Query Protection** – Detects `DELETE` and `UPDATE` statements that do not contain a `WHERE` clause.
- **Parentheses Validation** – Identifies unmatched opening and closing parentheses.
- **Semicolon Detection** – Warns when SQL queries are missing a trailing semicolon.
- **SQL Formatting** – Converts SQL keywords to uppercase and formats major clauses onto separate lines.
- **Flexible Input** – Supports both inline SQL queries and `.sql` file inputs.
- **Lightweight & Dependency-Free** – Uses Python's built-in `re` module for validation and formatting.

## Project Structure

```text
sql-validator-cli/
│
├── sqlcheck/
│   ├── __init__.py
│   └── cli.py
│
├── .gitignore
├── pyproject.toml
└── README.md
```

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/samruddhinakate22/sql-validator-cli.git
```

**2. Navigate to the project directory**

```bash
cd sql-validator-cli
```

**3. Install the package**

```bash
pip install .
```

For development mode:

```bash
pip install -e .
```

## Usage

SQLCheck CLI supports two input methods.

### 1. Validate an Inline SQL Query

```bash
sqlcheck "select id, name from users where age > 20 order by name"
```

### 2. Validate a SQL File

```bash
sqlcheck path/to/query.sql
```

## Example

**Input Query**

```sql
select id, name from users where age > 20 order by name
```

**Validation Report**

```text
--- Validation Report ---
Warning: Query does not end with a semicolon (;).
```

**Formatted SQL**

```sql
SELECT id, name
FROM users
WHERE age > 20
ORDER BY name
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.8+ | Core implementation |
| Regular Expressions (`re`) | SQL validation and formatting |
| Setuptools | Package installation |
| pyproject.toml | Project configuration |

## Current Limitations

- Uses regex-based validation rather than a complete SQL parser.
- Does not currently provide dialect-specific validation for PostgreSQL, MySQL, or SQL Server.
- Basic `WHERE` detection does not guarantee that a destructive query is safe.
- Formatting supports selected SQL clauses rather than complete SQL formatting rules.

**Note:** SQLCheck CLI is a lightweight pre-execution checker, not a replacement for database-level validation or transaction safety mechanisms.

## Roadmap

Planned enhancements include:

- [ ] SQL dialect-aware validation and formatting.
- [ ] Multi-statement query support.
- [ ] Improved destructive-query detection.
- [ ] JSON validation reports.
- [ ] CI/CD integration and configurable exit codes.
- [ ] Automated unit testing with `pytest`.

## Contributing

Contributions, suggestions, and bug reports are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement and test your changes.
4. Submit a pull request.

## Author

**Samruddhi Nakate**

[GitHub](https://github.com/samruddhinakate22)

## License

This project is licensed under the [MIT License](LICENSE).
