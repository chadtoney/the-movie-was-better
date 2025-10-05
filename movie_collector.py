"""Module for fetching movie data from OMDb and TMDb APIs."""
import requests
import time
from typing import Dict, Optional
import config


class MovieDataCollector:
    """Collects movie data from various APIs."""
    
    def __init__(self):
        self.omdb_api_key = config.OMDB_API_KEY
        self.tmdb_api_key = config.TMDB_API_KEY
        
    def get_movie_from_omdb(self, title: str, year: Optional[int] = None) -> Optional[Dict]:
        """
        Fetch movie data from OMDb API.
        
        Args:
            title: Movie title to search for
            year: Optional year to narrow down search
            
        Returns:
            Dictionary with movie data or None if not found
        """
        if not self.omdb_api_key:
            print("Warning: OMDB_API_KEY not set in .env file")
            return None
            
        params = {
            'apikey': self.omdb_api_key,
            't': title,
            'type': 'movie',
            'plot': 'short'
        }
        
        if year:
            params['y'] = str(year)
            
        try:
            response = requests.get(config.OMDB_BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if data.get('Response') == 'True':
                return {
                    'title': data.get('Title'),
                    'year': data.get('Year'),
                    'imdb_rating': data.get('imdbRating'),
                    'imdb_votes': data.get('imdbVotes'),
                    'runtime': data.get('Runtime'),
                    'genre': data.get('Genre'),
                    'director': data.get('Director'),
                    'actors': data.get('Actors'),
                    'box_office': data.get('BoxOffice'),
                    'plot': data.get('Plot'),
                    'imdb_id': data.get('imdbID')
                }
            else:
                print(f"Movie not found in OMDb: {title}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Error fetching from OMDb: {e}")
            return None
            
    def get_movie_from_tmdb(self, title: str, year: Optional[int] = None) -> Optional[Dict]:
        """
        Fetch movie data from TMDb API.
        
        Args:
            title: Movie title to search for
            year: Optional year to narrow down search
            
        Returns:
            Dictionary with movie data or None if not found
        """
        if not self.tmdb_api_key:
            print("Warning: TMDB_API_KEY not set in .env file")
            return None
            
        # Search for the movie
        search_url = f"{config.TMDB_BASE_URL}/search/movie"
        params = {
            'api_key': self.tmdb_api_key,
            'query': title
        }
        
        if year:
            params['year'] = str(year)
            
        try:
            response = requests.get(search_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if data.get('results'):
                # Get the first result
                movie = data['results'][0]
                movie_id = movie['id']
                
                # Get detailed movie info
                detail_url = f"{config.TMDB_BASE_URL}/movie/{movie_id}"
                detail_response = requests.get(
                    detail_url,
                    params={'api_key': self.tmdb_api_key},
                    timeout=10
                )
                detail_response.raise_for_status()
                detail_data = detail_response.json()
                
                return {
                    'tmdb_id': detail_data.get('id'),
                    'title': detail_data.get('title'),
                    'year': detail_data.get('release_date', '')[:4],
                    'tmdb_rating': detail_data.get('vote_average'),
                    'tmdb_votes': detail_data.get('vote_count'),
                    'revenue': detail_data.get('revenue'),
                    'budget': detail_data.get('budget'),
                    'popularity': detail_data.get('popularity'),
                    'overview': detail_data.get('overview')
                }
            else:
                print(f"Movie not found in TMDb: {title}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Error fetching from TMDb: {e}")
            return None
            
    def get_combined_movie_data(self, title: str, year: Optional[int] = None) -> Dict:
        """
        Fetch movie data from multiple sources and combine.
        
        Args:
            title: Movie title to search for
            year: Optional year to narrow down search
            
        Returns:
            Combined dictionary with movie data from all sources
        """
        print(f"Fetching movie data for: {title}" + (f" ({year})" if year else ""))
        
        combined_data = {
            'movie_title': title,
            'movie_year': year
        }
        
        # Get OMDb data
        omdb_data = self.get_movie_from_omdb(title, year)
        if omdb_data:
            combined_data.update(omdb_data)
            
        time.sleep(0.25)  # Rate limiting
        
        # Get TMDb data
        tmdb_data = self.get_movie_from_tmdb(title, year)
        if tmdb_data:
            combined_data.update(tmdb_data)
            
        return combined_data


if __name__ == "__main__":
    # Test the collector
    collector = MovieDataCollector()
    
    # Test with a well-known book adaptation
    test_movie = collector.get_combined_movie_data("The Lord of the Rings: The Fellowship of the Ring", 2001)
    
    print("\nTest Results:")
    for key, value in test_movie.items():
        print(f"{key}: {value}")
