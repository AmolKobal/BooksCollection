# Quick Start Guide - Book Collection Manager

## 🚀 Start the Application (< 5 minutes)

### Step 1: Install Python Dependencies
```bash
cd BookCollection
pip install -r requirements.txt
```

### Step 2: Run the Flask Server
```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debugger is active!
 * Debugger PIN: XXX-XXX-XXX
```

### Step 3: Open in Browser
Navigate to: **http://localhost:5000**

You'll see the Book Collection Manager loaded with 4 sample books!

---

## 📚 What You Can Do

### Add a Book
1. Fill out the "Add New Book" form
2. Enter required fields: **Title** and **Author**
3. Add optional details: ISBN, publication date, genres, description
4. Set reading status (Not Started / Reading / Completed)
5. Set purchase status (Want to Buy / Purchased / Borrowed / Own)
6. Add rating (1-5 stars)
7. Click **"Save Book"**

Example:
```
Title: Dune
Author: Frank Herbert
Genres: Science Fiction, Adventure, Classic
Reading Status: Reading
Purchase Status: Own
Rating: 5
```

### View All Books
All your books appear as cards in the "Your Books" section:
- Each card shows full book details
- Genre tags are displayed
- Star rating shows visually
- Status badges indicate reading/purchase status
- Metadata shows ISBN, publication date, added date

### Edit a Book
1. Click **"✏️ Edit"** button on any book card
2. Form will populate with current book data
3. Change any fields
4. Click **"Save Book"** to update

### Delete a Book
1. Click **"🗑️ Delete"** button on any book card
2. Confirm the deletion when prompted
3. Book is removed immediately

### Filter Books
Use the filter panel to narrow down books:

**By Reading Status:**
- Not Started
- Currently Reading
- Completed

**By Purchase Status:**
- Want to Buy
- Purchased
- Borrowed
- Own

**By Author:**
- Type author name to search (case-insensitive)

**Clear Filters:**
- Click "Clear Filters" to reset and see all books

---

## 🔌 API Endpoints

All API calls use JSON format. Base URL: `http://localhost:5000/api/books`

### Get All Books
```bash
curl http://localhost:5000/api/books
```

With filters:
```bash
curl "http://localhost:5000/api/books?reading_status=completed"
curl "http://localhost:5000/api/books?purchase_status=own"
curl "http://localhost:5000/api/books?author=tolkien"
```

### Get Specific Book
```bash
curl http://localhost:5000/api/books/{book_id}
```

### Add Book
```bash
curl -X POST http://localhost:5000/api/books \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Hobbit",
    "author": "J.R.R. Tolkien",
    "genres": ["Fantasy", "Adventure"],
    "reading_status": "not_started",
    "purchase_status": "want_to_buy"
  }'
```

### Update Book
```bash
curl -X PUT http://localhost:5000/api/books/{book_id} \
  -H "Content-Type: application/json" \
  -d '{
    "reading_status": "reading",
    "rating": 4
  }'
```

### Delete Book
```bash
curl -X DELETE http://localhost:5000/api/books/{book_id}
```

### Health Check
```bash
curl http://localhost:5000/health
```

---

## 📊 Sample Data

The app starts with 4 sample books:

1. **The Great Gatsby** by F. Scott Fitzgerald
   - Status: Completed
   - Rating: 5/5
   - Genre: Fiction, Classic, American

2. **To Kill a Mockingbird** by Harper Lee
   - Status: Currently Reading
   - Rating: 5/5
   - Genre: Fiction, Classic, Drama

3. **1984** by George Orwell
   - Status: Not Started
   - Genre: Fiction, Dystopian, Science Fiction

4. **The Catcher in the Rye** by J.D. Salinger
   - Status: Completed
   - Rating: 4/5
   - Genre: Fiction, Coming-of-age, Classic

You can edit, delete, or add new books - sample data resets if you restart the app.

---

## 🧪 Run Tests

Verify all functionality works:
```bash
python test_api.py
```

Expected output: **9/9 tests passed** ✅

Test coverage includes:
- ✅ Create book
- ✅ Read books (single and all)
- ✅ Update book
- ✅ Delete book
- ✅ Filter operations
- ✅ Error handling

---

## 📁 File Structure

```
BookCollection/
├── app.py                  # Main Flask app - START HERE
├── README.md              # Full documentation
├── ARCHITECTURE.md        # Design details
├── test_api.py           # Test suite
├── requirements.txt       # Dependencies
├── config.py             # Configuration
│
├── models/
│   └── book.py          # Book model + enums
│
├── database/
│   ├── db_interface.py  # Abstract interface
│   └── in_memory_db.py  # Current storage
│
├── routes/
│   └── book_routes.py   # API endpoints
│
├── templates/
│   └── index.html       # Web page
│
└── static/
    ├── css/style.css    # Styling
    └── js/script.js     # Frontend logic
```

---

## ⚙️ Configuration

Edit `config.py` to customize:

```python
class DevelopmentConfig(Config):
    DEBUG = True           # Enable debug mode
    ENV = 'development'    # Environment type
```

---

## 🔍 Browser Console

If something doesn't work, check browser console:
1. Press **F12** to open Developer Tools
2. Click **Console** tab
3. Look for error messages
4. Common issues:
   - Flask server not running (port 5000)
   - Network error (check URL)
   - JavaScript error (check code)

---

## 📝 Book Fields Explained

| Field | Required | Type | Notes |
|-------|----------|------|-------|
| Title | Yes | Text | Book name |
| Author | Yes | Text | Author name |
| ISBN | No | Text | Book code for identification |
| Publication Date | No | Date | YYYY-MM-DD format |
| Genres | No | Text | Comma-separated list |
| Description | No | Text | Book summary |
| Reading Status | No | Enum | not_started / reading / completed |
| Purchase Status | No | Enum | want_to_buy / purchased / borrowed / own |
| Rating | No | Number | 1-5 stars |

---

## ⏸️ Stop the Application

1. In the terminal, press **Ctrl+C**
2. The Flask server will stop
3. Unsaved changes will be lost (in-memory storage)

---

## 🔧 Troubleshooting

### Port 5000 Already in Use
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (if PID is 1234)
taskkill /PID 1234 /F

# Or use a different port in app.py:
app.run(port=8000)
```

### Module Not Found Error
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Browser Shows Blank Page
```
1. Check browser console (F12)
2. Ensure Flask server is running
3. Clear browser cache (Ctrl+Shift+Delete)
4. Try accessing http://127.0.0.1:5000/health
```

### Changes Not Showing
```
1. Refresh browser (Ctrl+R or Cmd+R)
2. Hard refresh (Ctrl+Shift+R or Cmd+Shift+R)
3. Check browser console for errors
```

---

## 🎓 Learning Resources

- **Flask Documentation:** https://flask.palletsprojects.com/
- **RESTful API Design:** https://restfulapi.net/
- **Python ABC (Abstract Base Classes):** https://docs.python.org/3/library/abc.html
- **Design Patterns:** See ARCHITECTURE.md

---

## 🎯 Next Steps (Phase II)

Plan to add persistent database:
1. Replace `InMemoryDB` with `SQLiteDB` or `PostgresDB`
2. Add user authentication
3. Implement advanced filtering
4. Add reading statistics
5. Export/import functionality

The architecture is ready - just swap the database implementation!

---

## 📞 Support

- Check README.md for complete documentation
- Review ARCHITECTURE.md for design details
- Run test_api.py to verify functionality
- Check browser console (F12) for errors
- Enable debug mode in config.py for verbose output

---

Happy reading! 📚✨
