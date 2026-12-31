// Global state
let allBooks = [];
let editingBookId = null;
let currentFilters = {};
let pendingDeleteBookId = null;

// API Base URL
const API_BASE = '/api/books';

// Initialize app on page load
document.addEventListener('DOMContentLoaded', () => {
    loadBooks();

    // Close modal when clicking outside of modal content
    const deleteModal = document.getElementById('deleteModal');
    window.addEventListener('click', (event) => {
        if (event.target === deleteModal) {
            closeDeleteModal();
        }
    });

    // Close modal with ESC key
    document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape') {
            closeDeleteModal();
        }
    });
});

// Load all books from backend
async function loadBooks() {
    try {
        const response = await fetch(`${API_BASE}`);
        const result = await response.json();

        if (result.success) {
            allBooks = result.data;
            renderBooks(allBooks);
            updateBookCount();
        }
    } catch (error) {
        showAlert('Error loading books', 'error');
        console.error(error);
    }
}

// Handle form submission
async function handleFormSubmit(event) {
    event.preventDefault();

    const formData = getFormData();

    try {
        let response;

        if (editingBookId) {
            // Update existing book
            response = await fetch(`${API_BASE}/${editingBookId}`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            });

            if (response.ok) {
                showAlert(`Book "${formData.title}" updated successfully!`, 'success');
            }
        } else {
            // Create new book
            response = await fetch(API_BASE, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            });

            if (response.ok) {
                showAlert(`Book "${formData.title}" added successfully!`, 'success');
            }
        }

        if (!response.ok) {
            const error = await response.json();
            showAlert(error.error || 'Error saving book', 'error');
            return;
        }

        // Close modal and refresh list
        closeBookModal();
        resetForm();
        loadBooks();
    } catch (error) {
        showAlert('Error saving book', 'error');
        console.error(error);
    }
}

// Extract form data
function getFormData() {
    const genres = document.getElementById('genres').value
        .split(',')
        .map(g => g.trim())
        .filter(g => g.length > 0);

    const rating = document.getElementById('rating').value;

    return {
        title: document.getElementById('title').value,
        author: document.getElementById('author').value,
        isbn: document.getElementById('isbn').value,
        publication_date: document.getElementById('publication_date').value,
        genres: genres,
        description: document.getElementById('description').value,
        reading_status: document.getElementById('reading_status').value,
        purchase_status: document.getElementById('purchase_status').value,
        rating: rating ? parseInt(rating) : null,
        image_data: selectedImageData || editingImageData || null
    };
}

// Populate form for editing
function populateForm(book) {
    editingBookId = book.id;
    document.getElementById('formTitle').textContent = 'Edit Book';
    document.getElementById('title').value = book.title;
    document.getElementById('author').value = book.author;
    document.getElementById('isbn').value = book.isbn;
    document.getElementById('publication_date').value = book.publication_date;
    document.getElementById('genres').value = book.genres.join(', ');
    document.getElementById('description').value = book.description;
    document.getElementById('reading_status').value = book.reading_status;
    document.getElementById('purchase_status').value = book.purchase_status;
    document.getElementById('rating').value = book.rating || '';

    // Handle image preview
    selectedImageData = null;
    if (book.image_data) {
        editingImageData = book.image_data;
        const previewImg = document.getElementById('previewImg');
        previewImg.src = book.image_data;
        document.getElementById('imagePreview').style.display = 'block';
    } else {
        editingImageData = null;
        document.getElementById('imagePreview').style.display = 'none';
    }
    document.getElementById('bookImage').value = '';

    // Open modal for editing
    openBookModal();
}

// Book form modal handlers
function openBookModal() {
    // If not editing, ensure the form is reset for a new book
    if (!editingBookId) resetForm();
    const modal = document.getElementById('bookModal');
    if (modal) modal.style.display = 'flex';
}

function closeBookModal() {
    const modal = document.getElementById('bookModal');
    if (modal) modal.style.display = 'none';
}

// Close book modal when clicking outside or pressing ESC
window.addEventListener('click', (event) => {
    const bookModal = document.getElementById('bookModal');
    if (bookModal && event.target === bookModal) {
        closeBookModal();
    }
});

document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
        closeBookModal();
    }
});

// Reset form
function resetForm() {
    document.getElementById('bookForm').reset();
    editingBookId = null;
    editingImageData = null;
    selectedImageData = null;
    document.getElementById('formTitle').textContent = 'Add New Book';
    document.getElementById('imagePreview').style.display = 'none';
}

// Render books grid
function renderBooks(books) {
    const booksTable = document.getElementById('booksTable');
    const emptyState = document.getElementById('emptyState');

    if (books.length === 0) {
        booksTable.innerHTML = '';
        emptyState.style.display = 'block';
        return;
    }

    emptyState.style.display = 'none';
    booksTable.innerHTML = books.map(book => createBookCard(book)).join('');
}

// Create a book card HTML
function createBookCard(book) {
    const genresTags = book.genres
        .map(genre => `<span class="genre-tag">${escapeHtml(genre)}</span>`)
        .join('');

    const rating = book.rating
        ? `<div class="rating"><span class="rating-stars">${'★'.repeat(book.rating)}${'☆'.repeat(5 - book.rating)}</span> (${book.rating}/5)</div>`
        : '';

    const readingStatusClass = `status-${book.reading_status}`;
    const purchaseStatusClass = `status-${book.purchase_status}`;

    const bookImage = book.image_data
        ? `<div class="book-image-container"><img src="${book.image_data}" alt="${escapeHtml(book.title)}" class="book-image"></div>`
        : '';

    return `
        <div class="book-card">
            ${bookImage}
            <div class="book-card-header">
                <div class="book-title">${escapeHtml(book.title)}</div>
                <div class="book-author">by ${escapeHtml(book.author)}</div>
                ${book.isbn ? `<div class="book-isbn">ISBN: ${escapeHtml(book.isbn)}</div>` : ''}
            </div>
            
            ${genresTags ? `<div class="book-genres">${genresTags}</div>` : ''}
            
            ${book.description ? `<div class="book-description">${escapeHtml(book.description)}</div>` : ''}
            
            ${rating}
            
            <div class="book-metadata">
                <div class="status-badge ${readingStatusClass}">
                    Reading: ${formatStatus(book.reading_status)}
                </div>
                <div class="status-badge ${purchaseStatusClass}">
                    Purchase: ${formatStatus(book.purchase_status)}
                </div>
                
                <div class="metadata-item">
                    <span class="metadata-label">Added:</span>
                    <span class="metadata-value">${new Date(book.created_at).toLocaleDateString()}</span>
                </div>
                ${book.publication_date ? `
                    <div class="metadata-item">
                        <span class="metadata-label">Published:</span>
                        <span class="metadata-value">${book.publication_date}</span>
                    </div>
                ` : ''}
            </div>
            
            <div class="book-actions">
                <button class="btn btn-edit" onclick="editBook('${book.id}')">✏️ Edit</button>
                <button class="btn btn-danger" onclick="deleteBook('${book.id}')">🗑️ Delete</button>
            </div>
        </div>
    `;
}

// Edit book
async function editBook(bookId) {
    try {
        const response = await fetch(`${API_BASE}/${bookId}`);
        const result = await response.json();

        if (result.success) {
            populateForm(result.data);
        } else {
            showAlert('Error loading book details', 'error');
        }
    } catch (error) {
        showAlert('Error loading book', 'error');
        console.error(error);
    }
}

// Delete book
function deleteBook(bookId) {
    const bookTitle = allBooks.find(b => b.id === bookId)?.title || 'Book';

    pendingDeleteBookId = bookId;
    document.getElementById('deleteBookTitle').textContent = bookTitle;

    const deleteModal = document.getElementById('deleteModal');
    deleteModal.style.display = 'block';
}

// Close delete modal
function closeDeleteModal() {
    const deleteModal = document.getElementById('deleteModal');
    deleteModal.style.display = 'none';
    pendingDeleteBookId = null;
}

// Confirm and execute delete
async function confirmDelete() {
    if (!pendingDeleteBookId) return;

    const bookId = pendingDeleteBookId;
    const bookTitle = allBooks.find(b => b.id === bookId)?.title || 'Book';

    closeDeleteModal();

    try {
        const response = await fetch(`${API_BASE}/${bookId}`, {
            method: 'DELETE'
        });

        if (response.ok) {
            showAlert(`"${bookTitle}" deleted successfully!`, 'success');
            loadBooks();
        } else {
            const error = await response.json();
            showAlert(error.error || 'Error deleting book', 'error');
        }
    } catch (error) {
        showAlert('Error deleting book', 'error');
        console.error(error);
    }
}

// Apply filters
async function applyFilters() {
    const readingStatus = document.getElementById('filterReadingStatus').value;
    const purchaseStatus = document.getElementById('filterPurchaseStatus').value;
    const author = document.getElementById('filterAuthor').value;

    currentFilters = {};

    let url = API_BASE;
    const params = new URLSearchParams();

    if (readingStatus) {
        params.append('reading_status', readingStatus);
        currentFilters.reading_status = readingStatus;
    }
    if (purchaseStatus) {
        params.append('purchase_status', purchaseStatus);
        currentFilters.purchase_status = purchaseStatus;
    }
    if (author) {
        params.append('author', author);
        currentFilters.author = author;
    }

    if (params.toString()) {
        url += '?' + params.toString();
    }

    try {
        const response = await fetch(url);
        const result = await response.json();

        if (result.success) {
            renderBooks(result.data);
            updateBookCount(result.data.length);
        }
    } catch (error) {
        showAlert('Error applying filters', 'error');
        console.error(error);
    }
}

// Clear filters
function clearFilters() {
    document.getElementById('filterReadingStatus').value = '';
    document.getElementById('filterPurchaseStatus').value = '';
    document.getElementById('filterAuthor').value = '';

    currentFilters = {};
    renderBooks(allBooks);
    updateBookCount();
}

// Update book count
function updateBookCount(count = null) {
    const bookCount = count !== null ? count : allBooks.length;
    document.getElementById('bookCount').textContent = `${bookCount} book${bookCount !== 1 ? 's' : ''}`;
}

// Show alert
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.innerHTML = `
        <span>${message}</span>
        <button class="alert-close" onclick="this.parentElement.remove()">✕</button>
    `;

    const mainElement = document.querySelector('main');
    mainElement.insertBefore(alertDiv, mainElement.firstChild);

    // Auto-remove after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

// Format status text
function formatStatus(status) {
    return status
        .split('_')
        .map(word => word.charAt(0).toUpperCase() + word.slice(1))
        .join(' ');
}

// Escape HTML special characters
function escapeHtml(unsafe) {
    return unsafe
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
}

// Handle image preview
let selectedImageData = null;

function handleImagePreview(event) {
    const file = event.target.files[0];

    if (!file) {
        return;
    }

    // Validate file type
    if (!file.type.startsWith('image/')) {
        showAlert('Please select a valid image file', 'error');
        event.target.value = '';
        return;
    }

    // Validate file size (max 5MB)
    if (file.size > 5 * 1024 * 1024) {
        showAlert('Image size must be less than 5MB', 'error');
        event.target.value = '';
        return;
    }

    // Read file as base64
    const reader = new FileReader();
    reader.onload = function (e) {
        selectedImageData = e.target.result;

        // Show preview
        const previewImg = document.getElementById('previewImg');
        previewImg.src = selectedImageData;

        const imagePreview = document.getElementById('imagePreview');
        imagePreview.style.display = 'block';
    };

    reader.readAsDataURL(file);
}

// Remove selected image
function removeImage() {
    selectedImageData = null;
    document.getElementById('bookImage').value = '';
    document.getElementById('imagePreview').style.display = 'none';
    document.getElementById('previewImg').src = '';
}

// Store image data for editing
let editingImageData = null;
