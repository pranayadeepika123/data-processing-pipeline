import pandas as pd
import logging, yaml, os, sys

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def load_config():
    with open("config.yaml") as f:
        return yaml.safe_load(f)

def load_data(path):
    if path.endswith(".csv"):
        return pd.read_csv(path)
    elif path.endswith(".json"):
        return pd.read_json(path)
    else:
        raise ValueError("Only CSV/JSON supported")

def clean_data(df, config):
    logger.info("Cleaning started...")
    # Missing values handle
    for col in config['numeric_cols']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            df[col] = df[col].fillna(df[col].median())
    for col in config['categorical_cols']:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown").astype(str).str.strip()
    df = df.drop_duplicates()
    logger.info(f"Cleaned rows: {len(df)}")
    return df

def main():
    config = load_config()
    df = load_data(config['input_path'])
    df = clean_data(df, config)
    os.makedirs("data", exist_ok=True)
    df.to_csv(config['output_path'], index=False)
    logger.info(f"Saved to {config['output_path']}")

if __name__ == "__main__":
    main()