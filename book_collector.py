"""Module for fetching book data from Google Books and Open Library APIs."""
import requests
import time
from typing import Dict, Optional, List
import config


class BookDataCollector:
    """Collects book data from various APIs."""
    
    def get_book_from_google_books(self, title: str, author: Optional[str] = None) -> Optional[Dict]:
        """
        Fetch book data from Google Books API.
        
        Args:
            title: Book title to search for
            author: Optional author to narrow down search
            
        Returns:
            Dictionary with book data or None if not found
        """
        search_query = title
        if author:
            search_query += f" {author}"
            
        params = {
            'q': search_query,
            'maxResults': 1
        }
        
        try:
            response = requests.get(
                f"{config.GOOGLE_BOOKS_BASE_URL}/volumes",
                params=params,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            if data.get('totalItems', 0) > 0:
                book = data['items'][0]['volumeInfo']
                
                # Extract ratings if available
                average_rating = book.get('averageRating')
                ratings_count = book.get('ratingsCount')
                
                return {
                    'book_title': book.get('title'),
                    'book_authors': ', '.join(book.get('authors', [])),
                    'book_published_date': book.get('publishedDate'),
                    'google_books_rating': average_rating,
                    'google_books_ratings_count': ratings_count,
                    'book_page_count': book.get('pageCount'),
                    'book_categories': ', '.join(book.get('categories', [])),
                    'book_description': book.get('description'),
                    'google_books_id': data['items'][0].get('id')
                }
            else:
                print(f"Book not found in Google Books: {title}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Error fetching from Google Books: {e}")
            return None
            
    def get_book_from_open_library(self, title: str, author: Optional[str] = None) -> Optional[Dict]:
        """
        Fetch book data from Open Library API.
        
        Args:
            title: Book title to search for
            author: Optional author to narrow down search
            
        Returns:
            Dictionary with book data or None if not found
        """
        search_query = title
        if author:
            search_query += f" {author}"
            
        params = {
            'title': title,
            'limit': 1
        }
        
        try:
            response = requests.get(
                f"{config.OPEN_LIBRARY_BASE_URL}/search.json",
                params=params,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            if data.get('numFound', 0) > 0:
                book = data['docs'][0]
                
                # Get work details for ratings
                work_key = book.get('key')
                ratings_data = None
                
                if work_key:
                    try:
                        ratings_response = requests.get(
                            f"{config.OPEN_LIBRARY_BASE_URL}{work_key}/ratings.json",
                            timeout=10
                        )
                        if ratings_response.status_code == 200:
                            ratings_data = ratings_response.json()
                    except:
                        pass
                
                result = {
                    'open_library_key': book.get('key'),
                    'book_first_publish_year': book.get('first_publish_year'),
                    'book_isbn': book.get('isbn', [None])[0] if book.get('isbn') else None,
                    'book_number_of_pages': book.get('number_of_pages_median'),
                }
                
                if ratings_data:
                    summary = ratings_data.get('summary', {})
                    result['open_library_rating'] = summary.get('average')
                    result['open_library_ratings_count'] = summary.get('count')
                
                return result
            else:
                print(f"Book not found in Open Library: {title}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Error fetching from Open Library: {e}")
            return None
            
    def get_combined_book_data(self, title: str, author: Optional[str] = None) -> Dict:
        """
        Fetch book data from multiple sources and combine.
        
        Args:
            title: Book title to search for
            author: Optional author to narrow down search
            
        Returns:
            Combined dictionary with book data from all sources
        """
        print(f"Fetching book data for: {title}" + (f" by {author}" if author else ""))
        
        combined_data = {
            'search_book_title': title,
            'search_book_author': author
        }
        
        # Get Google Books data
        google_data = self.get_book_from_google_books(title, author)
        if google_data:
            combined_data.update(google_data)
            
        time.sleep(0.25)  # Rate limiting
        
        # Get Open Library data
        ol_data = self.get_book_from_open_library(title, author)
        if ol_data:
            combined_data.update(ol_data)
            
        return combined_data


if __name__ == "__main__":
    # Test the collector
    collector = BookDataCollector()
    
    # Test with a well-known book
    test_book = collector.get_combined_book_data(
        "The Lord of the Rings: The Fellowship of the Ring",
        "J.R.R. Tolkien"
    )
    
    print("\nTest Results:")
    for key, value in test_book.items():
        print(f"{key}: {value}")
