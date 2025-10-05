# Power BI Integration Guide

This guide will help you import and visualize the Movies vs Books data in Power BI.

## 📥 Importing Data

### Step 1: Load the Data

1. Open **Power BI Desktop**
2. Click **Home** → **Get Data** → **Text/CSV** (or **Excel**)
3. Browse to your `output` folder
4. Select `movies_vs_books.csv` (or `movies_vs_books.xlsx`)
5. Click **Open**
6. In the preview window, click **Load**

### Step 2: Review Data Types

Power BI should auto-detect most data types, but verify:

1. Click on **Data** view (left sidebar)
2. Check these columns and adjust if needed:
   - `movie_year` → Whole Number
   - `imdb_rating` → Decimal Number
   - `box_office` → Text (contains $ and commas) or Currency
   - `revenue` → Whole Number
   - `budget` → Whole Number
   - `google_books_rating` → Decimal Number

## 🔄 Data Transformations

### Clean Box Office Data

The `box_office` field from OMDb contains text like "$123,456,789". To use it numerically:

1. Go to **Transform Data** (Power Query Editor)
2. Select the `box_office` column
3. Click **Transform** → **Replace Values**
   - Value to Find: `$`
   - Replace With: *(empty)*
4. Click **Transform** → **Replace Values**
   - Value to Find: `,`
   - Replace With: *(empty)*
5. Right-click column header → **Change Type** → **Decimal Number**
6. Rename to `box_office_numeric`
7. Click **Close & Apply**

### Create Calculated Columns

In the **Data** view, create these useful columns:

#### 1. Normalized Movie Rating (to 5-star scale)
```DAX
Movie Rating (5-star) = [imdb_rating] / 2
```

#### 2. Rating Difference
```DAX
Rating Difference = [Movie Rating (5-star)] - [google_books_rating]
```

#### 3. Revenue in Millions
```DAX
Revenue (Millions) = [revenue] / 1000000
```

#### 4. ROI Percentage
```DAX
ROI % = 
IF(
    [budget] > 0,
    (([revenue] - [budget]) / [budget]) * 100,
    BLANK()
)
```

#### 5. Era Classification
```DAX
Era = 
SWITCH(
    TRUE(),
    [movie_year] < 1980, "Classic (Before 1980)",
    [movie_year] < 2000, "Modern (1980-1999)",
    [movie_year] < 2010, "Contemporary (2000-2009)",
    "Recent (2010+)"
)
```

## 📊 Suggested Visualizations

### Dashboard Layout Idea

```
┌─────────────────────────────────────────────────────┐
│  MOVIES VS BOOKS: WHICH WAS BETTER?                 │
├──────────────┬──────────────┬──────────────┬────────┤
│ Total Movies │  Avg Movie   │  Avg Book    │  Total │
│     Card     │  Rating Card │ Rating Card  │Revenue │
├──────────────┴──────────────┴──────────────┴────────┤
│                                                      │
│  Rating Comparison Scatter Chart                    │
│  (X: Book Rating, Y: Movie Rating, Size: Revenue)   │
│                                                      │
├─────────────────────┬────────────────────────────────┤
│                     │                                │
│  Top 10 Revenue     │  Rating Difference Bar Chart  │
│  Bar Chart          │  (Which performed better?)    │
│                     │                                │
├─────────────────────┴────────────────────────────────┤
│                                                      │
│  Detailed Table with Slicers                        │
│                                                      │
└──────────────────────────────────────────────────────┘
```

### 1. Key Metrics Cards (Top Row)

Create 4 cards showing:

**Card 1: Total Movies**
- Visualization: Card
- Field: Count of `movie_title`

**Card 2: Average Movie Rating**
- Visualization: Card
- Field: Average of `imdb_rating`
- Format: 1 decimal place

**Card 3: Average Book Rating**
- Visualization: Card
- Field: Average of `google_books_rating`
- Format: 1 decimal place

**Card 4: Total Box Office**
- Visualization: Card
- Field: Sum of `Revenue (Millions)`
- Format: Currency, 0 decimals, with "M" suffix

### 2. Rating Comparison Scatter Chart

**Visualization**: Scatter Chart
- **X-Axis**: `google_books_rating`
- **Y-Axis**: `imdb_rating` (or `Movie Rating (5-star)`)
- **Values**: `movie_title`
- **Size**: `Revenue (Millions)`
- **Legend**: `genre` (if you want to color by genre)

**Add Reference Lines**:
- Add X-axis constant line at average book rating
- Add Y-axis constant line at average movie rating

### 3. Top Movies by Revenue

**Visualization**: Clustered Bar Chart (horizontal)
- **Axis**: `movie_title`
- **Value**: `Revenue (Millions)`
- **Filters**: Top 10 by Revenue
- **Data Labels**: On

### 4. Which Performed Better?

**Visualization**: Clustered Bar Chart
- **Axis**: `movie_title`
- **Value**: `Rating Difference`
- **Data Colors**: 
  - Conditional formatting: Red for negative (book was better)
  - Green for positive (movie was better)
- **Sort**: By `Rating Difference` descending

### 5. Ratings Over Time

**Visualization**: Line Chart
- **Axis**: `movie_year`
- **Values**: 
  - Average of `imdb_rating`
  - Average of `google_books_rating` (multiply by 2 to normalize)
- **Legend**: Will show both lines

### 6. Genre Breakdown

**Visualization**: Treemap or Pie Chart
- **Group**: `genre` (you may need to split this in Power Query)
- **Values**: Count of movies

### 7. Detailed Table

**Visualization**: Table
- **Columns**:
  - `movie_title`
  - `movie_year`
  - `imdb_rating`
  - `book_title`
  - `google_books_rating`
  - `Revenue (Millions)`
  - `Rating Difference`

### 8. ROI Analysis

**Visualization**: Scatter Chart
- **X-Axis**: `budget` (in millions)
- **Y-Axis**: `revenue` (in millions)
- **Values**: `movie_title`
- **Size**: `ROI %`

Add a diagonal reference line to show break-even point.

## 🎨 Formatting Tips

### Color Scheme

Use a consistent color scheme that works with the movie/book theme:

**Option 1: Classic Cinema**
- Primary: `#D4AF37` (Gold)
- Secondary: `#2C3E50` (Dark Blue)
- Accent: `#E74C3C` (Red)

**Option 2: Library Tones**
- Primary: `#8B4513` (Saddle Brown)
- Secondary: `#F4E5D3` (Cream)
- Accent: `#2E8B57` (Sea Green)

### Conditional Formatting

**For Rating Difference column:**
1. Select the visual
2. Format → Conditional formatting → Background color
3. Rules:
   - If value < 0: Red gradient (book was better)
   - If value > 0: Green gradient (movie was better)
   - If value = 0: Yellow (tie)

### Slicers for Filtering

Add slicers for:
- `movie_year` (range slider)
- `genre` (list)
- `Era` (list)
- `director` (list)

## 📈 Advanced DAX Measures

### Movies That Beat Their Books

```DAX
Movies Better Than Books = 
CALCULATE(
    COUNT([movie_title]),
    [Rating Difference] > 0
)
```

### Books That Beat Their Movies

```DAX
Books Better Than Movies = 
CALCULATE(
    COUNT([movie_title]),
    [Rating Difference] < 0
)
```

### Percentage of Movies Better

```DAX
% Movies Better = 
DIVIDE(
    [Movies Better Than Books],
    COUNT([movie_title]),
    0
) * 100
```

### Average Revenue for Highly-Rated Movies

```DAX
Avg Revenue (High Rated) = 
CALCULATE(
    AVERAGE([revenue]),
    [imdb_rating] >= 8
)
```

## 🔧 Troubleshooting

**Problem**: Ratings don't look right
- **Solution**: Make sure IMDB ratings are on a 10-point scale and Google Books on a 5-point scale. Normalize them for fair comparison.

**Problem**: Box office values show as text
- **Solution**: Follow the "Clean Box Office Data" steps above in Power Query.

**Problem**: Genres appear as comma-separated text
- **Solution**: In Power Query, use "Split Column" → "By Delimiter" → "Comma" to create separate genre columns, or create a separate Genres table.

**Problem**: Some movies have missing data
- **Solution**: Filter out rows with blank ratings in your visuals, or use DAX to handle blanks:
  ```DAX
  Rating Clean = IF(ISBLANK([imdb_rating]), 0, [imdb_rating])
  ```

## 📱 Publishing

Once your report is ready:

1. Click **File** → **Publish** → **Publish to Power BI**
2. Sign in to your Power BI account
3. Select a workspace
4. Share the link with others!

## 💡 Tips for Better Insights

1. **Add a narrative**: Use a text box to highlight interesting findings
2. **Use tooltips**: Add custom tooltips showing book descriptions when hovering over movies
3. **Drill-through pages**: Create detail pages that show up when clicking on a specific movie
4. **Bookmarks**: Create bookmarks for different views (e.g., "Movies Better", "Books Better", "All")

---

**Enjoy your analysis! 🎬📚**
