# Load configuration
import yaml
import os

def load_config(config_file):
    config_path = os.path.join(os.path.dirname(__file__), "..", "config", config_file)
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

