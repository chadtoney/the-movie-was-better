# Movies vs Books: Data Comparison Tool

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

A Python tool to collect and compare data between movies and the books they were based on. This tool gathers data from multiple APIs including IMDB ratings, box office numbers, and book ratings to create a comprehensive dataset for analysis in Power BI or other visualization tools.

![Movies vs Books Banner](https://img.shields.io/badge/Movies-vs-Books-ff69b4?style=for-the-badge)

## ✨ Features

- 🎬 Fetch movie data from OMDb and TMDb APIs (IMDB ratings, box office, revenue, budget)
- 📚 Fetch book data from Google Books and Open Library APIs
- 📊 Export to CSV format ready for Power BI
- 🔄 Automatic rate limiting to respect API quotas
- 💾 Clean, structured data with 37+ fields per movie-book pair
- 📈 Includes 15 popular adaptations out of the box

## 🎯 Perfect For

- Data analysts comparing entertainment media
- Power BI enthusiasts building visualization projects
- Movie/book fans settling the eternal "which was better?" debate
- Students learning data collection and API integration

## 📊 Data Sources

- **OMDb API** - IMDB ratings, box office, movie metadata
- **TMDb (The Movie Database)** - Additional movie data, revenue, budget
- **Google Books API** - Book ratings and metadata
- **Open Library API** - Additional book information

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- API keys (free registration required):
  - [OMDb API Key](http://www.omdbapi.com/apikey.aspx) - Free tier: 1,000 requests/day
  - [TMDb API Key](https://www.themoviedb.org/settings/api) - Free account required

### Installation

1. **Clone or download this repository**

2. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Set up your API keys:**
   - Copy `.env.example` to `.env`:
     ```powershell
     Copy-Item .env.example .env
     ```
   - Edit `.env` and add your API keys:
     ```
     OMDB_API_KEY=your_actual_key_here
     TMDB_API_KEY=your_actual_key_here
     ```

### Running the Script

Run the main script to collect data for the sample list of movie adaptations:

```powershell
python main.py
```

This will:
- Fetch data from all configured APIs
- Combine the data into a single dataset
- Export to both CSV and Excel formats in the `output/` folder

## 📁 Output Files

The script generates two files in the `output/` directory:

- **`movies_vs_books.csv`** - CSV format, ideal for Power BI
- **`movies_vs_books.xlsx`** - Excel format with auto-formatted columns

## 📈 Data Fields

The dataset includes the following fields:

### Movie Data
- `movie_title` - Movie title
- `movie_year` - Release year
- `imdb_rating` - IMDB rating (1-10 scale)
- `imdb_votes` - Number of IMDB votes
- `tmdb_rating` - TMDb rating (1-10 scale)
- `box_office` - Box office revenue (domestic)
- `revenue` - Worldwide revenue from TMDb
- `budget` - Movie budget
- `runtime` - Movie duration
- `genre` - Movie genres
- `director` - Director name
- `actors` - Main cast

### Book Data
- `book_title` - Book title
- `book_authors` - Author(s)
- `book_published_date` - Publication date
- `google_books_rating` - Google Books rating (1-5 scale)
- `google_books_ratings_count` - Number of ratings
- `open_library_rating` - Open Library rating
- `book_page_count` - Number of pages
- `book_categories` - Book genres/categories

## 🎨 Using with Power BI

### Import the Data

1. Open Power BI Desktop
2. Click **Get Data** → **Text/CSV** or **Excel**
3. Navigate to `output/movies_vs_books.csv` or `movies_vs_books.xlsx`
4. Click **Load**

### Suggested Visualizations

1. **Scatter Plot**: IMDB Rating (X) vs Google Books Rating (Y)
   - Size: Box Office Revenue
   - Legend: Genre

2. **Bar Chart**: Top 10 Movies by Box Office Revenue
   - Compare with their book ratings

3. **Line Chart**: Ratings Over Time
   - Show movie and book ratings by release year

4. **Cards**: Display key metrics
   - Average IMDB rating
   - Average book rating
   - Total box office

5. **Table**: Detailed comparison view
   - Movie title, year, ratings, box office, book title, book ratings

### Data Transformations in Power BI

You may want to add calculated columns:

```DAX
// Rating Difference (Movie - Book, normalized)
Rating_Difference = [imdb_rating] / 2 - [google_books_rating]

// Revenue in Millions
Revenue_Millions = [revenue] / 1000000

// ROI (Return on Investment)
ROI = ([revenue] - [budget]) / [budget]
```

## 🔧 Customization

### Adding Your Own Movies

Edit the `SAMPLE_ADAPTATIONS` list in `main.py`:

```python
SAMPLE_ADAPTATIONS = [
    # (Movie Title, Year, Book Title, Author)
    ("The Matrix", 1999, "Neuromancer", "William Gibson"),
    ("Blade Runner", 1982, "Do Androids Dream of Electric Sheep?", "Philip K. Dick"),
    # Add more...
]
```

### Using the Collectors Individually

You can use the collectors as standalone modules:

```python
from movie_collector import MovieDataCollector
from book_collector import BookDataCollector

# Fetch movie data only
movie_collector = MovieDataCollector()
movie_data = movie_collector.get_combined_movie_data("Inception", 2010)

# Fetch book data only
book_collector = BookDataCollector()
book_data = book_collector.get_combined_book_data("Dune", "Frank Herbert")
```

## 📝 Notes

### API Rate Limits

- **OMDb**: 1,000 requests/day (free tier)
- **TMDb**: 40 requests every 10 seconds
- **Google Books**: No API key required, reasonable use expected
- **Open Library**: No API key required, reasonable use expected

The script includes automatic rate limiting (0.25s delay between calls).

### Missing Data

Some fields may be empty if:
- The API doesn't have the data
- The movie/book wasn't found
- Different titles are used across databases

### Goodreads Alternative

Note: Goodreads API is no longer available for new developers. This tool uses:
- **Google Books** as the primary source for book ratings
- **Open Library** as a secondary source

Google Books ratings use a 1-5 scale, while IMDB uses 1-10, so you may want to normalize them in Power BI.

## 🐛 Troubleshooting

**"Movie not found" or "Book not found" errors:**
- Try adjusting the title (use exact titles from IMDB/Google Books)
- Check for special characters or subtitles
- Verify the year is correct

**API key errors:**
- Make sure your `.env` file exists and contains valid keys
- Check that you've activated your API keys on the provider websites

**Rate limit errors:**
- Wait a few minutes and try again
- Consider upgrading to a paid API tier if needed

## 📜 License

This project is provided as-is for educational and personal use. See [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**Ideas for contributions:**
- Add more movie/book adaptations to the sample list
- Additional data sources or APIs
- Better error handling and retry logic
- Data visualization examples
- Support for other export formats

## 📧 Support

For issues or questions:
1. Check the [troubleshooting section](#-troubleshooting) in this README
2. Review API documentation for each service
3. Open an issue on GitHub with:
   - A clear description of the problem
   - Steps to reproduce
   - Your Python version and OS
   - Any error messages

## ⭐ Show Your Support

If you find this project useful, please consider:
- Giving it a ⭐ on GitHub
- Sharing it with others who might find it useful
- Contributing improvements or additional adaptations

## 📚 Related Projects

Check out these other tools for media data analysis:
- [OMDb API](http://www.omdbapi.com/) - The Open Movie Database
- [TMDb](https://www.themoviedb.org/) - The Movie Database
- [Google Books API](https://developers.google.com/books)

## 🙏 Acknowledgments

- Thanks to all the free API providers making this project possible
- Inspired by the eternal debate: "The book was better!"

---

**Made with ❤️ for movie and book lovers everywhere | Happy analyzing! 📚🎬**
