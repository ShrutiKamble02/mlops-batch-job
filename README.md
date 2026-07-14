# MLOps Batch Job

## Overview

This project implements a minimal MLOps-style batch processing pipeline in Python as part of an ML Engineering technical assessment. The application demonstrates core MLOps concepts including configuration management, data validation, reproducibility, structured logging, metrics generation, and deployment readiness.

The pipeline reads market data from a CSV file, validates the input and configuration, computes a rolling mean on the close price, generates binary trading signals, and records execution metrics in JSON format along with detailed logs. The project is designed to be deterministic through configurable random seeds and includes a Dockerfile for containerized execution.

## Features

- Loads configuration from a YAML file
- Reads and validates CSV input data
- Computes rolling mean on the `close` column
- Generates binary trading signals
- Produces structured metrics in JSON format
- Creates detailed execution logs
- Supports deterministic execution using a configurable random seed
- Includes a Dockerfile for containerized execution

## Project Structure

```
mlops-batch-job/
│── run.py
│── config.yaml
│── data.csv
│── requirements.txt
│── Dockerfile
│── README.md
│── metrics.json
└── run.log
```

## Requirements

- Python 3.9 or later
- pandas
- numpy
- PyYAML

## Installation

Clone the repository:

```bash
git clone https://github.com/ShrutiKsmble02/mlops-batch-job.git
cd mlops-batch-job
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Run the application using:

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

On successful execution, the program generates:

- `metrics.json`
- `run.log`

and prints the metrics JSON to the console.

## Example Output

```json
{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4989,
    "latency_ms": 15,
    "seed": 42,
    "status": "success"
}
```

## Docker

A Dockerfile is included as part of the assessment requirements.

Build the Docker image:

```bash
docker build -t mlops-task .
```

Run the container:

```bash
docker run --rm mlops-task
```

> **Note:** Docker execution could not be verified on the development machine because Docker Desktop was unavailable. The application was fully tested through local Python execution, and the required Dockerfile is included.

## Technologies Used

- Python
- Pandas
- NumPy
- PyYAML
- Logging
- Argparse
- JSON
- Docker

## Author

Shruti Kamble
