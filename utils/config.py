# utils/config.py
import os
from dotenv import load_dotenv
load_dotenv()

BASE_URL = os.getenv("BASE_URL", "http://the-internet.herokuapp.com")
VALID_USERNAME = os.getenv("VALID_USERNAME", "tomsmith")
VALID_PASSWORD = os.getenv("VALID_PASSWORD", "SuperSecretPassword!")
HEADLESS = os.getenv("HEADLESS", "true").lower() in ("true", "1", "yes")
