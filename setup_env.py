import os

def load_env():
    """Load environment variables from .env file."""
    if os.path.exists(".env"):
        with open(".env", "r") as f:
            for line in f:
                if line.strip() and not line.startswith("#"):
                    key, value = line.strip().split("=", 1)
                    os.environ[key] = value.strip('"').strip("'")
    else:
        print("Warning: .env file not found. Ensure API keys are set in the environment.")

# Load env immediately when module is imported
load_env()

def _set_env(var: str):
    if not os.environ.get(var):
        print(f"Warning: {var} not found in environment.")
