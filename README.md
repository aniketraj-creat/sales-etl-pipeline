# Sales Data ETL Pipeline

## Overview

A beginner-friendly batch ETL pipeline built using Python, Pandas, SQLAlchemy, and SQLite.

## Architecture

CSV → Extract → Clean → Transform → Load → SQL Analysis

## Technologies

- Python
- Pandas
- SQL
- SQLAlchemy
- SQLite
- Git/GitHub

## ETL Process

### Extract
Reads raw sales data from a CSV file using Pandas.

### Clean
- Removes duplicate records
- Handles missing values
- Converts data types
- Converts date columns

### Transform
- Calculates total sales
- Aggregates sales by category
- Creates analysis-ready datasets

### Load
Loads transformed datasets into SQLite tables.

### Analysis
Uses SQL queries to analyze sales by category, city, and product.

## Project Structure

sales-etl-pipeline/
├── data/
├── src/
├── requirements.txt
└── README.md