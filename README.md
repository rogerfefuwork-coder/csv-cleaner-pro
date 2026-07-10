# CSV Cleaner Pro

A simple Python data-cleaning project that reads a messy CSV file, normalizes text fields, removes duplicates, detects missing values, and exports a cleaned dataset with a quality report.

## Features

- Loads CSV data with pandas
- Normalizes names
- Converts emails to lowercase
- Standardizes city names
- Converts age values to nullable integers
- Removes duplicate rows
- Detects missing values
- Exports a cleaned CSV file
- Generates a text cleaning report

## Project files

- `cleaner.py` — main cleaning script
- `clientes_sucios.csv` — sample messy input data
- `clientes_limpios.csv` — cleaned output data
- `reporte_limpieza.txt` — generated cleaning report

## Technologies

- Python 3
- pandas

## How to run

1. Install pandas:

```bash
python -m pip install pandas
```

2. Run the script:

```bash
python cleaner.py
```

## Example

### Input

```text
nombre,email,ciudad,edad
 Roger ,ROGER@EMAIL.COM,barcelona,19
Ana,ana@email.com,Barcelona,25
ana,ANA@EMAIL.COM, barcelona ,25
Carlos,,Madrid,31
Lucia,lucia@email.com,madrid,
 Roger ,ROGER@EMAIL.COM,barcelona,19
```

### Output

```text
nombre,email,ciudad,edad
Roger,roger@email.com,Barcelona,19
Ana,ana@email.com,Barcelona,25
Carlos,,Madrid,31
Lucia,lucia@email.com,Madrid,
```

## Cleaning report

The script also generates a text report with:

- Number of original rows
- Number of final rows
- Number of removed duplicates
- Missing values by column

Example:

```text
--- REPORTE DE LIMPIEZA ---
Filas originales: 6
Filas finales: 4
Duplicados eliminados: 2

Valores vacíos por columna:
nombre    0
email     1
ciudad    0
edad      1
```

## Purpose

This project was created as a portfolio project to demonstrate basic data-cleaning skills using Python and pandas.

## Author

Roger Fernández