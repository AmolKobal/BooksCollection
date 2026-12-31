import os
from flask import Flask, render_template
from config import config
from database import InMemoryDB
from routes import book_routes

def create_app(config_name='development'):
    """
    Application factory for creating Flask app instances
    
    Args:
        config_name (str): Configuration name (development, testing, production)
        
    Returns:
        Flask: Configured Flask application instance
    """
    app = Flask(__name__, 
                template_folder='templates',
                static_folder='static')
    
    # Load configuration
    app.config.from_object(config.get(config_name, config['default']))
    
    # Initialize in-memory database
    app.db = InMemoryDB()
    
    # Add some sample books for testing
    _add_sample_books(app.db)
    
    # Register blueprints
    app.register_blueprint(book_routes)
    
    # Main route
    @app.route('/')
    def index():
        """Render the main page"""
        return render_template('index.html')
    
    @app.route('/health')
    def health():
        """Health check endpoint"""
        return {'status': 'ok', 'service': 'Book Collection Manager'}, 200
    
    return app

def _add_sample_books(db):
    """
    Add sample books to the database for initial testing
    
    Args:
        db (DBInterface): Database instance
    """
    from models import Book
    
    sample_books = [
        {
            'title': 'The Great Gatsby',
            'author': 'F. Scott Fitzgerald',
            'isbn': '978-0-7432-7356-5',
            'publication_date': '1925-04-10',
            'genres': ['Fiction', 'Classic', 'American'],
            'description': 'A classic American novel set in the Jazz Age.',
            'reading_status': 'completed',
            'purchase_status': 'own',
            'rating': 5
        },
        {
            'title': 'To Kill a Mockingbird',
            'author': 'Harper Lee',
            'isbn': '978-0-06-112008-4',
            'publication_date': '1960-07-11',
            'genres': ['Fiction', 'Classic', 'Drama'],
            'description': 'A gripping tale of race and justice in the American South.',
            'reading_status': 'reading',
            'purchase_status': 'own',
            'rating': 5
        },
        {
            'title': '1984',
            'author': 'George Orwell',
            'isbn': '978-0-452-26244-9',
            'publication_date': '1949-06-08',
            'genres': ['Fiction', 'Dystopian', 'Science Fiction'],
            'description': 'A dystopian novel about totalitarianism and mass surveillance.',
            'reading_status': 'not_started',
            'purchase_status': 'own',
            'rating': None
        },
        {
            'title': 'The Catcher in the Rye',
            'author': 'J.D. Salinger',
            'isbn': '978-0-316-76948-0',
            'publication_date': '1951-07-16',
            'genres': ['Fiction', 'Coming-of-age', 'Classic'],
            'description': 'A controversial novel about adolescence and alienation.',
            'reading_status': 'completed',
            'purchase_status': 'borrowed',
            'rating': 4
        }
    ]
    
    for book_data in sample_books:
        book = Book.from_dict(book_data)
        db.create(book)

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
