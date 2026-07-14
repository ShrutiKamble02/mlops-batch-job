import argparse
import json
import logging
import os
import sys
import time

import numpy as np
import pandas as pd
import yaml


def write_metrics(output_file, metrics):
    """Write metrics to JSON file."""
    with open(output_file, "w") as f:
        json.dump(metrics, f, indent=4)


def main():
    start_time = time.time()

    parser = argparse.ArgumentParser(description="MLOps Batch Job")
    parser.add_argument("--input", required=True, help="Input CSV file")
    parser.add_argument("--config", required=True, help="Configuration YAML file")
    parser.add_argument("--output", required=True, help="Output metrics JSON")
    parser.add_argument("--log-file", required=True, help="Log file")

    args = parser.parse_args()

    # Default version (used if config can't be read)
    version = "unknown"

    # Configure logging
    logging.basicConfig(
        filename=args.log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

    logging.info("===== Job Started =====")

    try:
        # -----------------------------
        # Validate Config File
        # -----------------------------
        if not os.path.exists(args.config):
            raise FileNotFoundError(f"Config file not found: {args.config}")

        with open(args.config, "r") as file:
            config = yaml.safe_load(file)

        required_keys = ["seed", "window", "version"]

        for key in required_keys:
            if key not in config:
                raise ValueError(f"Missing config field: {key}")

        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)

        logging.info(
            f"Config Loaded | seed={seed}, window={window}, version={version}"
        )

        # -----------------------------
        # Validate CSV
        # -----------------------------
        if not os.path.exists(args.input):
            raise FileNotFoundError(f"Input file not found: {args.input}")

        if os.path.getsize(args.input) == 0:
            raise ValueError("CSV file is empty")

        try:
            df = pd.read_csv(args.input)
        except Exception:
            raise ValueError("Invalid CSV format")

        if df.empty:
            raise ValueError("CSV contains no rows")

        if "close" not in df.columns:
            raise ValueError("Required column 'close' not found")

        logging.info(f"Rows Loaded: {len(df)}")

        # -----------------------------
        # Processing
        # -----------------------------
        logging.info("Calculating rolling mean...")

        df["rolling_mean"] = df["close"].rolling(window=window).mean()

        logging.info("Generating signals...")

        df["signal"] = (
            (df["close"] > df["rolling_mean"])
            .fillna(False)
            .astype(int)
        )

        rows_processed = len(df)
        signal_rate = float(df["signal"].mean())

        latency_ms = int((time.time() - start_time) * 1000)

        metrics = {
            "version": version,
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": round(signal_rate, 4),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success",
        }

        write_metrics(args.output, metrics)

        logging.info(f"Metrics: {metrics}")
        logging.info("===== Job Completed Successfully =====")

        print(json.dumps(metrics, indent=4))

        sys.exit(0)

    except Exception as e:

        logging.exception("Job Failed")

        error_metrics = {
            "version": version,
            "status": "error",
            "error_message": str(e),
        }

        write_metrics(args.output, error_metrics)

        print(json.dumps(error_metrics, indent=4))

        sys.exit(1)


if __name__ == "__main__":
    main()