import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    def __init__(self):
        self.model_name = os.getenv("MODEL_NAME")

config = Config()
