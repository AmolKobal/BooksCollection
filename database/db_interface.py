from abc import ABC, abstractmethod

class DBInterface(ABC):
    """
    Abstract database interface for book management
    Defines the contract for CRUD operations
    """
    
    @abstractmethod
    def create(self, book):
        """
        Create a new book record
        
        Args:
            book (Book): Book object to create
            
        Returns:
            Book: Created book with assigned ID
        """
        pass
    
    @abstractmethod
    def read(self, book_id):
        """
        Read a single book by ID
        
        Args:
            book_id (str): Book ID
            
        Returns:
            Book: Book object or None if not found
        """
        pass
    
    @abstractmethod
    def read_all(self):
        """
        Read all books
        
        Returns:
            list: List of all Book objects
        """
        pass
    
    @abstractmethod
    def update(self, book_id, book):
        """
        Update an existing book
        
        Args:
            book_id (str): Book ID to update
            book (Book): Updated book object
            
        Returns:
            Book: Updated book object or None if not found
        """
        pass
    
    @abstractmethod
    def delete(self, book_id):
        """
        Delete a book by ID
        
        Args:
            book_id (str): Book ID to delete
            
        Returns:
            bool: True if deleted, False if not found
        """
        pass
    
    @abstractmethod
    def filter(self, **kwargs):
        """
        Filter books by criteria
        
        Args:
            **kwargs: Filter criteria (e.g., reading_status='completed', author='Tolkien')
            
        Returns:
            list: List of Book objects matching criteria
        """
        pass
