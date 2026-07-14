# MLOps Batch Job

## Overview

This project implements a minimal MLOps-style batch processing pipeline in Python.

Features:

- YAML configuration
- Input validation
- Rolling mean calculation
- Binary signal generation
- Metrics generation
- Structured logging
- Docker support

---

## Requirements

- Python 3.9+
- pandas
- numpy
- PyYAML

---

## Install

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---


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
