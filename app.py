from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from datetime import datetime

app = Flask(__name__)

# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'root',  # Change to your MySQL username
    'password': 'Akash2007',  # Change to your MySQL password
    'database': 'book_collection'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/books')
def books():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Search functionality
    search = request.args.get('search', '')
    if search:
        cursor.execute("""
            SELECT * FROM books 
            WHERE title LIKE %s OR author LIKE %s 
            ORDER BY date_added DESC
        """, (f'%{search}%', f'%{search}%'))
    else:
        cursor.execute("SELECT * FROM books ORDER BY date_added DESC")
    
    books = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('books.html', books=books, search=search)

@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        genre = request.form['genre']
        year_published = request.form['year_published']
        rating = request.form['rating']
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO books (title, author, genre, year_published, rating)
            VALUES (%s, %s, %s, %s, %s)
        """, (title, author, genre, year_published, rating))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return redirect(url_for('books'))
    
    return render_template('add_book.html')

@app.route('/delete_book/<int:book_id>')
def delete_book(book_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM books WHERE id = %s", (book_id,))
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('books'))

if __name__ == '__main__':
    app.run(debug=True)