# Sales Analytics Project

## Project Overview

This project demonstrates a simple sales data analytics workflow using Python, SQL, and DuckDB.

The objective is to analyze sales data, calculate total revenue, and identify revenue trends by product and customer. The project transforms raw sales data into meaningful business insights.

## Technologies Used

- **Python** – Data processing and analytics
- **SQL** – Data querying and analysis
- **DuckDB** – Analytical database
- **CSV** – Sales data storage

## Project Structure

```text
sales-analytics-project/
│
├── data/
│   └── sales.csv
│
├── sql/
│   ├── analysis.sql
│   └── data_model.sql
│
├── src/
│   └── transform.py
│
├── main.py
├── .gitignore
└── README.md
```

## Key Features

- Sales data processing using Python
- SQL-based analytical queries
- Revenue analysis by product
- Revenue analysis by customer
- Data transformation and aggregation using DuckDB

## Analysis Results

The project analyzes sales data and generates the following results:

### Total Revenue

**8,000**

### Revenue by Product

| Product | Revenue |
|---|---:|
| Laptop | 3,600 |
| Phone | 3,200 |
| Tablet | 1,200 |

### Revenue by Customer

| Customer | Revenue |
|---|---:|
| Bob | 3,200 |
| Alice | 2,800 |
| David | 1,200 |
| Emma | 800 |

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/spqdot/sales-analytics-project.git
```

### 2. Navigate to the project directory

```bash
cd sales-analytics-project
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

Install the required Python packages used by the project.

```bash
pip install duckdb
```

### 6. Run the application

```bash
python main.py
```

## Business Insights

- Laptop sales generated the highest revenue.
- Phone sales contributed the second-highest revenue.
- Bob was the highest-revenue customer.
- The analysis demonstrates how SQL and Python can be used to extract useful business insights from sales data.

## Author

**Shrabani Panigrahi**

GitHub: [spqdot](https://github.com/spqdot)
