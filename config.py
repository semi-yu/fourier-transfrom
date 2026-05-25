import os

from dotenv import load_dotenv


load_dotenv(dotenv_path="config.env")

class Config:
    RATE = int(os.getenv("RATE"))
    CHUNK = int(os.getenv("CHUNK"))
    WIDTH = int(os.getenv("WIDTH"))
    HEIGHT = int(os.getenv("HEIGHT"))
