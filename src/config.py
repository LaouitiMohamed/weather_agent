"""Configuration module for the weather agent."""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Groq Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.1-8b-instant"  # Fast and free model offered by Groq

# Application Configuration
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
LOCATION = "Tunisia"

# Validate API Key
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in environment variables. Please check your .env file.")
