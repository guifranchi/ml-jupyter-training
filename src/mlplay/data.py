import os
import tarfile
import urllib.request
import pandas as pd

DOWNLOAD_ROOT = "https://raw.githubusercontent.com/ageron/handson-ml2/master/"
HOUSING_URL = DOWNLOAD_ROOT + "datasets/housing/housing.tgz"

# Default: ~/ml/datasets/housing
HOUSING_DIR = os.path.join(os.path.expanduser("~"), "ml", "datasets", "housing")

def fetch_housing_data(housing_url: str = HOUSING_URL, housing_path: str = HOUSING_DIR) -> str:
    """
    Download and extract the housing dataset safely.
    Returns the path where the data is extracted.
    """
    os.makedirs(housing_path, exist_ok=True)
    tgz_path = os.path.join(housing_path, "housing.tgz")

    # Download
    urllib.request.urlretrieve(housing_url, tgz_path)

    # Extract safely and silence 3.14 warning
    with tarfile.open(tgz_path, "r:gz") as tf:
        tf.extractall(path=housing_path, filter="data")

    return housing_path

def load_housing_data(housing_path: str = HOUSING_DIR) -> pd.DataFrame:
    """
    Load the extracted CSV into a DataFrame.
    """
    csv_path = os.path.join(housing_path, "housing.csv")
    return pd.read_csv(csv_path)

