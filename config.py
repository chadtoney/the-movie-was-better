"""Configuration management for API keys and settings."""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Keys
OMDB_API_KEY = os.getenv('OMDB_API_KEY', '')
TMDB_API_KEY = os.getenv('TMDB_API_KEY', '')

# API Endpoints
OMDB_BASE_URL = 'http://www.omdbapi.com/'
TMDB_BASE_URL = 'https://api.themoviedb.org/3'
GOOGLE_BOOKS_BASE_URL = 'https://www.googleapis.com/books/v1'
OPEN_LIBRARY_BASE_URL = 'https://openlibrary.org'

# Output settings
OUTPUT_DIR = 'output'
OUTPUT_CSV = os.path.join(OUTPUT_DIR, 'movies_vs_books.csv')
OUTPUT_EXCEL = os.path.join(OUTPUT_DIR, 'movies_vs_books.xlsx')

# Create output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)
