
import requests
import sqlite3


# Step 1: Fetch books from external API
def fetch_books():
    url = "https://openlibrary.org/search.json?q=python"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()
        return data.get("docs", [])

    except requests.exceptions.RequestException as e:
        print("API Error:", e)
        return []


# Step 2: Create SQLite database and table
def create_database():
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_key TEXT UNIQUE,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)

    conn.commit()
    return conn


# Step 3: Store books in database without duplicates
def store_books(conn, books):
    cursor = conn.cursor()
    inserted_count = 0

    for book in books:
        title = book.get("title")
        book_key = book.get("key")
        authors = book.get("author_name", [])
        author = ", ".join(authors) if authors else "Unknown"
        year = book.get("first_publish_year")

        if not title or not book_key:
            continue

        cursor.execute("""
            INSERT OR IGNORE INTO books
            (book_key, title, author, publication_year)
            VALUES (?, ?, ?, ?)
        """, (book_key, title, author, year))

        if cursor.rowcount > 0:
            inserted_count += 1

    conn.commit()
    print(f"{inserted_count} books inserted successfully.")


# Step 4: Retrieve and display books
def display_books(conn):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, author, publication_year
        FROM books
        ORDER BY id DESC
        LIMIT 20
    """)

    books = cursor.fetchall()

    print("\nBOOK RECORDS")
    print("-" * 80)

    for book in books:
        print(
            f"ID: {book[0]} | "
            f"Title: {book[1]} | "
            f"Author: {book[2]} | "
            f"Year: {book[3]}"
        )


# Step 5: Main execution
def main():
    books = fetch_books()

    if not books:
        print("No books retrieved from API.")
        return

    conn = create_database()

    try:
        store_books(conn, books)
        display_books(conn)

    finally:
        conn.close()


if __name__ == "__main__":
    main()
