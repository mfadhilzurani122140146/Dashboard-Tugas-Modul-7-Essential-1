import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
PATH_DATA = os.getenv("PATH_DATA", "./data")


def load_data():
    """
    Load clean auto MPG dataset.
    Returns cleaned pandas DataFrame with auto MPG data.
    """
    fname = "auto_mpg_clean.csv"
    path = os.path.join(PATH_DATA, fname)
    df = pd.read_csv(path)
    return df
