"""Main script to collect and combine movie and book data."""
import pandas as pd
from typing import List, Dict, Tuple, Optional
from movie_collector import MovieDataCollector
from book_collector import BookDataCollector
import config


class MoviesVsBooksCollector:
    """Main collector that combines movie and book data."""
    
    def __init__(self):
        self.movie_collector = MovieDataCollector()
        self.book_collector = BookDataCollector()
        
    def collect_data(self, adaptations: List[Tuple[str, int, str, str]]) -> pd.DataFrame:
        """
        Collect data for a list of book-to-movie adaptations.
        
        Args:
            adaptations: List of tuples containing (movie_title, year, book_title, author)
            
        Returns:
            DataFrame with combined movie and book data
        """
        all_data = []
        
        for movie_title, year, book_title, author in adaptations:
            print(f"\n{'='*60}")
            print(f"Processing: {movie_title} ({year})")
            print(f"Based on: {book_title} by {author}")
            print('='*60)
            
            # Collect movie data
            movie_data = self.movie_collector.get_combined_movie_data(movie_title, year)
            
            # Collect book data
            book_data = self.book_collector.get_combined_book_data(book_title, author)
            
            # Combine the data
            combined = {**movie_data, **book_data}
            all_data.append(combined)
            
            print(f"✓ Data collected successfully\n")
            
        # Convert to DataFrame
        df = pd.DataFrame(all_data)
        return df
        
    def export_to_csv(self, df: pd.DataFrame, filepath: Optional[str] = None):
        """Export DataFrame to CSV."""
        if filepath is None:
            filepath = config.OUTPUT_CSV
        df.to_csv(filepath, index=False)
        print(f"\n✓ Data exported to CSV: {filepath}")
        
    def export_to_excel(self, df: pd.DataFrame, filepath: Optional[str] = None):
        """Export DataFrame to Excel with formatting."""
        if filepath is None:
            filepath = config.OUTPUT_EXCEL
            
        # Create Excel writer
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Movies vs Books', index=False)
            
            # Auto-adjust column widths
            worksheet = writer.sheets['Movies vs Books']
            for idx, col in enumerate(df.columns):
                max_length = max(
                    df[col].astype(str).apply(len).max(),
                    len(col)
                )
                # Convert column index to Excel column letter
                col_letter = chr(65 + idx) if idx < 26 else chr(64 + idx // 26) + chr(65 + idx % 26)
                worksheet.column_dimensions[col_letter].width = min(max_length + 2, 50)
                
        print(f"✓ Data exported to Excel: {filepath}")


# Sample list of popular book-to-movie adaptations
SAMPLE_ADAPTATIONS = [
    # (Movie Title, Year, Book Title, Author)
    ("The Lord of the Rings: The Fellowship of the Ring", 2001, "The Fellowship of the Ring", "J.R.R. Tolkien"),
    ("Harry Potter and the Sorcerer's Stone", 2001, "Harry Potter and the Philosopher's Stone", "J.K. Rowling"),
    ("The Hunger Games", 2012, "The Hunger Games", "Suzanne Collins"),
    ("The Shawshank Redemption", 1994, "Rita Hayworth and Shawshank Redemption", "Stephen King"),
    ("Forrest Gump", 1994, "Forrest Gump", "Winston Groom"),
    ("Jurassic Park", 1993, "Jurassic Park", "Michael Crichton"),
    ("The Godfather", 1972, "The Godfather", "Mario Puzo"),
    ("Gone Girl", 2014, "Gone Girl", "Gillian Flynn"),
    ("The Martian", 2015, "The Martian", "Andy Weir"),
    ("Dune", 2021, "Dune", "Frank Herbert"),
    ("The Princess Bride", 1987, "The Princess Bride", "William Goldman"),
    ("Fight Club", 1999, "Fight Club", "Chuck Palahniuk"),
    ("The Great Gatsby", 2013, "The Great Gatsby", "F. Scott Fitzgerald"),
    ("To Kill a Mockingbird", 1962, "To Kill a Mockingbird", "Harper Lee"),
    ("The Silence of the Lambs", 1991, "The Silence of the Lambs", "Thomas Harris"),
]


def main():
    """Main function to run the data collection."""
    print("Movies vs Books Data Collector")
    print("="*60)
    print("\nThis script will collect data from multiple APIs:")
    print("  - OMDb API (IMDB ratings & box office)")
    print("  - TMDb API (additional movie data)")
    print("  - Google Books API (book ratings)")
    print("  - Open Library API (additional book data)")
    print("\nMake sure you have set up your API keys in the .env file!")
    print("="*60)
    
    # Initialize collector
    collector = MoviesVsBooksCollector()
    
    # Collect data for sample adaptations
    print(f"\nCollecting data for {len(SAMPLE_ADAPTATIONS)} adaptations...")
    df = collector.collect_data(SAMPLE_ADAPTATIONS)
    
    # Display summary
    print("\n" + "="*60)
    print("DATA COLLECTION COMPLETE")
    print("="*60)
    print(f"\nTotal records collected: {len(df)}")
    print(f"\nColumns in dataset: {len(df.columns)}")
    print("\nColumn names:")
    for col in df.columns:
        print(f"  - {col}")
    
    # Export data
    print("\n" + "="*60)
    print("EXPORTING DATA")
    print("="*60)
    collector.export_to_csv(df)
    # collector.export_to_excel(df)  # Excel export disabled
    
    # Display sample data
    print("\n" + "="*60)
    print("SAMPLE DATA (First 3 rows)")
    print("="*60)
    print(df.head(3).to_string())
    
    print("\n✓ All done! Your data is ready for Power BI.")
    print(f"\nFile created:")
    print(f"  - {config.OUTPUT_CSV}")


if __name__ == "__main__":
    main()
