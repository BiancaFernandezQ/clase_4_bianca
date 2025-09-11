#1.
import os # nos sirve para leer variables de entorno

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true" # activando modo headless