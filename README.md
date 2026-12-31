# 📚 Book Collection Manager

A Python web application to manage your personal book collection with full CRUD operations, reading and purchase status tracking, and a clean, intuitive web interface.

## Phase I - Features (In-Memory Storage)

- ✅ **View Books** - Browse all books in your collection with detailed information
- ✅ **Add Books** - Create new book records with comprehensive details
- ✅ **Edit Books** - Update book information and status
- ✅ **Delete Books** - Remove books from collection
- ✅ **Filter Books** - Filter by reading status, purchase status, or author
- ✅ **Status Management** - Track reading and purchase status for each book
- ✅ **Book Metadata** - Store title, author, ISBN, publication date, genres, description, rating
- ✅ **Abstract Database Layer** - Designed for easy migration to real database (Phase II)

## Project Structure

```
BookCollection/
├── app.py                    # Flask application entry point
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── models/
│   ├── __init__.py
│   └── book.py              # Book model with enums for statuses
├── database/
│   ├── __init__.py
│   ├── db_interface.py      # Abstract database interface
│   └── in_memory_db.py      # In-memory database implementation
├── routes/
│   ├── __init__.py
│   └── book_routes.py       # REST API endpoints
├── static/
│   ├── css/
│   │   └── style.css        # Application styling
│   └── js/
│       └── script.js        # Frontend logic
└── templates/
    └── index.html           # Main HTML template
```

## Book Data Model

Each book contains the following fields:

- **id** - Unique identifier (auto-generated UUID)
- **title** (required) - Book title
- **author** (required) - Author name
- **isbn** - ISBN code (optional)
- **publication_date** - Publication date in YYYY-MM-DD format (optional)
- **genres** - List of genre strings (optional)
- **description** - Book description/synopsis (optional)
- **reading_status** - Status: `not_started`, `reading`, `completed`
- **purchase_status** - Status: `want_to_buy`, `purchased`, `borrowed`, `own`
- **rating** - Rating from 1-5 (optional)
- **created_at** - Creation timestamp (auto-generated)

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Navigate to the project directory:**
   ```bash
   cd BookCollection
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open in browser:**
   - Navigate to `http://localhost:5000`
   - The app loads with 4 sample books for testing

## Usage

### Web Interface

1. **Add a Book:**
   - Fill out the form with book details
   - Genres should be comma-separated (e.g., "Fiction, Fantasy, Adventure")
   - Click "Save Book"

2. **View Books:**
   - All books are displayed as cards with complete information
   - Each card shows title, author, genres, status, rating, etc.

3. **Edit a Book:**
   - Click the "✏️ Edit" button on any book card
   - The form will populate with the book's current data
   - Update fields and click "Save Book"

4. **Delete a Book:**
   - Click the "🗑️ Delete" button on any book card
   - Confirm the deletion

5. **Filter Books:**
   - Use the filter section to narrow down books
   - Filter by reading status, purchase status, or author
   - Click "Clear Filters" to reset

### REST API Endpoints

All endpoints accept and return JSON data.

#### Get All Books
```
GET /api/books
```

Query parameters (optional):
- `reading_status` - Filter by reading status
- `purchase_status` - Filter by purchase status
- `author` - Filter by author name

Example:
```bash
curl http://localhost:5000/api/books?reading_status=completed
```

#### Get Single Book
```
GET /api/books/{book_id}
```

#### Create Book
```
POST /api/books
```

Example:
```bash
curl -X POST http://localhost:5000/api/books \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Hobbit",
    "author": "J.R.R. Tolkien",
    "isbn": "978-0-547-92777-8",
    "publication_date": "1937-09-21",
    "genres": ["Fantasy", "Adventure"],
    "description": "A fantasy adventure",
    "reading_status": "reading",
    "purchase_status": "own",
    "rating": 5
  }'
```

#### Update Book
```
PUT /api/books/{book_id}
```

Example:
```bash
curl -X PUT http://localhost:5000/api/books/{book_id} \
  -H "Content-Type: application/json" \
  -d '{
    "reading_status": "completed",
    "rating": 5
  }'
```

#### Delete Book
```
DELETE /api/books/{book_id}
```

#### Health Check
```
GET /health
```

## Database Layer Architecture

The application uses an abstract database layer for flexibility and extensibility.

### Interface (db_interface.py)
Defines the contract for all database implementations with abstract methods:
- `create(book)` - Create a new book
- `read(book_id)` - Get a single book
- `read_all()` - Get all books
- `update(book_id, book)` - Update a book
- `delete(book_id)` - Delete a book
- `filter(**kwargs)` - Filter books by criteria

### Current Implementation (in_memory_db.py)
Uses Python dictionaries for in-memory storage. Data persists only during the current session and resets when the app restarts.

### Phase II: Future Database Options
The architecture allows easy implementation of:
- SQLite (file-based)
- PostgreSQL (production database)
- MySQL
- MongoDB

Simply implement the `DBInterface` contract and swap the implementation in `app.py`.

## Configuration

Edit `config.py` to customize:
- Debug mode
- Secret key
- Environment-specific settings

## Sample Data

The application loads 4 sample books on startup:
1. The Great Gatsby - F. Scott Fitzgerald
2. To Kill a Mockingbird - Harper Lee
3. 1984 - George Orwell
4. The Catcher in the Rye - J.D. Salinger

These can be modified or removed in the `_add_sample_books()` function in `app.py`.

## Technologies Used

- **Backend:** Flask 2.3.0 (Python web framework)
- **Frontend:** Vanilla JavaScript, HTML5, CSS3
- **Storage:** In-memory dictionary (Phase I)
- **API:** RESTful JSON API

## Important Notes - Phase I

⚠️ **Data Persistence:**
- All data is stored in memory
- Data will reset when the application restarts
- This is intentional for Phase I (testing and development)

⚠️ **Limitations:**
- Single-server only (no persistence across deployments)
- No concurrent access handling
- Not suitable for production use

## Phase II - Next Steps

To implement database persistence:

1. Create a new database implementation class (e.g., `SQLiteDB`)
2. Implement the `DBInterface` abstract methods
3. Update `app.py` to use the new implementation
4. Update `requirements.txt` with database driver dependencies

Example:
```python
# In app.py
from database import SQLiteDB

app.db = SQLiteDB('books.db')  # Instead of InMemoryDB()
```

## Development

### Running Tests
Tests will be added in Phase II.

### Debugging
Set `DEBUG = True` in `config.py` (already set for development).

The Flask debugger provides:
- Interactive debugger on errors
- Debug PIN: 483-824-857
- Automatic reloading on code changes

## API Response Format

All API responses follow a consistent format:

**Success Response:**
```json
{
  "success": true,
  "data": {...},
  "count": 1
}
```

**Error Response:**
```json
{
  "success": false,
  "error": "Error message"
}
```

## Browser Compatibility

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (responsive design)

## License

This project is provided as-is for personal and educational use.

## Future Enhancements

- [ ] Database persistence (Phase II)
- [ ] User authentication and multi-user support
- [ ] Book search and recommendations
- [ ] Import/export functionality (CSV, JSON)
- [ ] Reading progress tracking
- [ ] Book ratings and reviews system
- [ ] Mobile app version
- [ ] Dark mode
- [ ] Statistics and analytics dashboard

## Support

For issues or questions, refer to the code documentation and comments throughout the codebase.
