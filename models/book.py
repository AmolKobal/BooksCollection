from datetime import datetime
from enum import Enum

class ReadingStatus(Enum):
    """Reading status enum"""
    NOT_STARTED = "not_started"
    READING = "reading"
    COMPLETED = "completed"

class PurchaseStatus(Enum):
    """Purchase status enum"""
    WANT_TO_BUY = "want_to_buy"
    PURCHASED = "purchased"
    BORROWED = "borrowed"
    OWN = "own"

class Book:
    """Book model representing a single book"""
    
    def __init__(self, title, author, id=None, isbn=None, publication_date=None, 
                 genres=None, description=None, reading_status=None, 
                 purchase_status=None, rating=None, created_at=None, image_data=None):
        """
        Initialize a Book object
        
        Args:
            title (str): Book title (required)
            author (str): Book author (required)
            id (str): Unique identifier (auto-generated if not provided)
            isbn (str): ISBN (optional)
            publication_date (str): Publication date in YYYY-MM-DD format (optional)
            genres (list): List of genre strings (optional)
            description (str): Book description (optional)
            reading_status (str): Reading status (optional, defaults to NOT_STARTED)
            purchase_status (str): Purchase status (optional, defaults to WANT_TO_BUY)
            rating (int): Rating 1-5 (optional)
            created_at (str): Creation timestamp (auto-generated if not provided)
            image_data (str): Base64-encoded image data (optional)
        """
        self.id = id or self._generate_id()
        self.title = title
        self.author = author
        self.isbn = isbn or ""
        self.publication_date = publication_date or ""
        self.genres = genres or []
        self.description = description or ""
        self.reading_status = reading_status or ReadingStatus.NOT_STARTED.value
        self.purchase_status = purchase_status or PurchaseStatus.WANT_TO_BUY.value
        self.rating = rating
        self.created_at = created_at or datetime.now().isoformat()
        self.image_data = image_data or None
    
    @staticmethod
    def _generate_id():
        """Generate a unique ID based on timestamp"""
        import uuid
        return str(uuid.uuid4())
    
    def to_dict(self):
        """Convert book to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'publication_date': self.publication_date,
            'genres': self.genres,
            'description': self.description,
            'reading_status': self.reading_status,
            'purchase_status': self.purchase_status,
            'rating': self.rating,
            'created_at': self.created_at,
            'image_data': self.image_data
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a Book object from dictionary"""
        return cls(
            title=data.get('title'),
            author=data.get('author'),
            id=data.get('id'),
            isbn=data.get('isbn'),
            publication_date=data.get('publication_date'),
            genres=data.get('genres', []),
            description=data.get('description'),
            reading_status=data.get('reading_status'),
            purchase_status=data.get('purchase_status'),
            rating=data.get('rating'),
            created_at=data.get('created_at'),
            image_data=data.get('image_data')
        )
    
    def __repr__(self):
        return f"<Book(id={self.id}, title={self.title}, author={self.author})>"
