# Logging básico
from datetime import datetime

def log(message: str):
    """Graba acciones importantes en un archivo logs.txt."""
    with open("logs.txt", "a") as f:
        f.write(f"{datetime.now()} - {message}\n")
