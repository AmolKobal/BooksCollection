from .db_interface import DBInterface
from models.book import Book

class InMemoryDB(DBInterface):
    """
    In-memory database implementation using Python dictionary
    Phase I: Temporary storage (data resets on app restart)
    """
    
    def __init__(self):
        """Initialize in-memory storage"""
        self._books = {}  # {book_id: Book}
    
    def create(self, book):
        """
        Create a new book record
        
        Args:
            book (Book): Book object to create
            
        Returns:
            Book: Created book with assigned ID
        """
        if isinstance(book, dict):
            book = Book.from_dict(book)
        
        self._books[book.id] = book
        return book
    
    def read(self, book_id):
        """
        Read a single book by ID
        
        Args:
            book_id (str): Book ID
            
        Returns:
            Book: Book object or None if not found
        """
        return self._books.get(book_id)
    
    def read_all(self):
        """
        Read all books
        
        Returns:
            list: List of all Book objects
        """
        return list(self._books.values())
    
    def update(self, book_id, book):
        """
        Update an existing book
        
        Args:
            book_id (str): Book ID to update
            book (Book): Updated book object with same or new ID
            
        Returns:
            Book: Updated book object or None if not found
        """
        if book_id not in self._books:
            return None
        
        if isinstance(book, dict):
            book = Book.from_dict(book)
        
        book.id = book_id  # Ensure ID consistency
        self._books[book_id] = book
        return book
    
    def delete(self, book_id):
        """
        Delete a book by ID
        
        Args:
            book_id (str): Book ID to delete
            
        Returns:
            bool: True if deleted, False if not found
        """
        if book_id in self._books:
            del self._books[book_id]
            return True
        return False
    
    def filter(self, **kwargs):
        """
        Filter books by criteria
        
        Args:
            **kwargs: Filter criteria (e.g., reading_status='completed', author='Tolkien')
            
        Returns:
            list: List of Book objects matching criteria
        """
        results = []
        
        for book in self._books.values():
            match = True
            
            for key, value in kwargs.items():
                if not hasattr(book, key):
                    match = False
                    break
                
                book_value = getattr(book, key)
                
                # Case-insensitive string matching for flexibility
                if isinstance(value, str) and isinstance(book_value, str):
                    if value.lower() not in book_value.lower():
                        match = False
                        break
                else:
                    if book_value != value:
                        match = False
                        break
            
            if match:
                results.append(book)
        
        return results
