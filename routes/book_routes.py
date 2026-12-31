from flask import Blueprint, request, jsonify
from models.book import Book

book_routes = Blueprint('books', __name__, url_prefix='/api/books')

def _get_db():
    """Get database instance from Flask app context"""
    from flask import current_app
    return current_app.db

@book_routes.route('', methods=['GET'])
def get_all_books():
    """Get all books with optional filtering"""
    db = _get_db()
    
    # Get filter parameters from query string
    reading_status = request.args.get('reading_status')
    purchase_status = request.args.get('purchase_status')
    author = request.args.get('author')
    genre = request.args.get('genre')
    
    # Build filter criteria
    filters = {}
    if reading_status:
        filters['reading_status'] = reading_status
    if purchase_status:
        filters['purchase_status'] = purchase_status
    if author:
        filters['author'] = author
    
    # Get books
    if filters:
        books = db.filter(**filters)
    else:
        books = db.read_all()
    
    # Filter by genre if provided (genres is a list, so need special handling)
    if genre:
        books = [b for b in books if genre.lower() in [g.lower() for g in b.genres]]
    
    # Convert to dicts
    books_data = [book.to_dict() for book in books]
    
    return jsonify({
        'success': True,
        'count': len(books_data),
        'data': books_data
    }), 200

@book_routes.route('/<book_id>', methods=['GET'])
def get_book(book_id):
    """Get a single book by ID"""
    db = _get_db()
    book = db.read(book_id)
    
    if not book:
        return jsonify({
            'success': False,
            'error': f'Book with id {book_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'data': book.to_dict()
    }), 200

@book_routes.route('', methods=['POST'])
def create_book():
    """Create a new book"""
    db = _get_db()
    data = request.get_json()
    
    # Validate required fields
    if not data or 'title' not in data or 'author' not in data:
        return jsonify({
            'success': False,
            'error': 'Missing required fields: title and author'
        }), 400
    
    try:
        book = Book.from_dict(data)
        created_book = db.create(book)
        
        return jsonify({
            'success': True,
            'data': created_book.to_dict()
        }), 201
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@book_routes.route('/<book_id>', methods=['PUT'])
def update_book(book_id):
    """Update an existing book"""
    db = _get_db()
    
    # Check if book exists
    existing_book = db.read(book_id)
    if not existing_book:
        return jsonify({
            'success': False,
            'error': f'Book with id {book_id} not found'
        }), 404
    
    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': 'Request body is empty'
        }), 400
    
    try:
        # Merge existing book data with update data
        book_data = existing_book.to_dict()
        book_data.update(data)
        book_data['id'] = book_id  # Ensure ID doesn't change
        
        book = Book.from_dict(book_data)
        updated_book = db.update(book_id, book)
        
        return jsonify({
            'success': True,
            'data': updated_book.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@book_routes.route('/<book_id>', methods=['DELETE'])
def delete_book(book_id):
    """Delete a book"""
    db = _get_db()
    
    # Check if book exists first
    book = db.read(book_id)
    if not book:
        return jsonify({
            'success': False,
            'error': f'Book with id {book_id} not found'
        }), 404
    
    success = db.delete(book_id)
    
    return jsonify({
        'success': success,
        'message': f'Book {book_id} deleted successfully'
    }), 200
