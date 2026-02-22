//Excel to PostgreSQL ETL Pipeline

This project demonstrates a simple ETL (Extract, Transform, Load) pipeline built using Python and PostgreSQL.

The pipeline:

Extracts sales data from an Excel file

Transforms the data using Python (pandas)

Loads data into a PostgreSQL staging table

Moves processed data into a Data Warehouse table (dw_sales)

Calculates derived metrics such as total_amount

🛠 Technologies Used

Python

pandas

psycopg2

PostgreSQL

This project follows a basic data engineering workflow using a staging layer before loading into the data warehouse.