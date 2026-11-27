
import csv
import sqlite3
import os


# Step 1: Read CSV file
def read_csv(filename):
    if not os.path.exists(filename):
        print("Error: CSV file not found.")
        return []

    try:
        with open(filename, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            required_columns = {"name", "email", "age", "city"}

            if not reader.fieldnames or not required_columns.issubset(
                set(reader.fieldnames)
            ):
                print("Error: CSV must contain name, email, age and city columns.")
                return []

            return list(reader)

    except (OSError, csv.Error) as e:
        print("CSV Error:", e)
        return []


# Step 2: Create SQLite database
def create_database():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            age INTEGER NOT NULL,
            city TEXT
        )
    """)

    conn.commit()
    return conn


# Step 3: Import CSV records into SQLite
def import_users(conn, records):
    cursor = conn.cursor()

    inserted_count = 0
    duplicate_count = 0
    invalid_count = 0

    for record in records:
        name = (record.get("name") or "").strip()
        email = (record.get("email") or "").strip().lower()
        age_value = (record.get("age") or "").strip()
        city = (record.get("city") or "").strip()

        # Validate required fields
        if not name or not email or not age_value:
            invalid_count += 1
            continue

        # Basic email validation
        if "@" not in email or "." not in email.split("@")[-1]:
            invalid_count += 1
            continue

        # Validate age
        try:
            age = int(age_value)

            if age < 0:
                invalid_count += 1
                continue

        except ValueError:
            invalid_count += 1
            continue

        # Insert record while preventing duplicate emails
        cursor.execute("""
            INSERT OR IGNORE INTO users
            (name, email, age, city)
            VALUES (?, ?, ?, ?)
        """, (name, email, age, city))

        if cursor.rowcount > 0:
            inserted_count += 1
        else:
            duplicate_count += 1

    conn.commit()

    print("\nIMPORT SUMMARY")
    print("-" * 40)
    print("Records inserted:", inserted_count)
    print("Duplicate records skipped:", duplicate_count)
    print("Invalid records skipped:", invalid_count)


# Step 4: Display imported users
def display_users(conn):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, email, age, city
        FROM users
        ORDER BY id
    """)

    users = cursor.fetchall()

    print("\nUSER DATABASE RECORDS")
    print("-" * 80)

    for user in users:
        print(
            f"ID: {user[0]} | "
            f"Name: {user[1]} | "
            f"Email: {user[2]} | "
            f"Age: {user[3]} | "
            f"City: {user[4]}"
        )

    print("\nTotal users in database:", len(users))


# Step 5: Main execution
def main():
    filename = input("Enter CSV filename (default: users.csv): ").strip()

    if not filename:
        filename = "users.csv"

    records = read_csv(filename)

    if not records:
        print("No valid CSV records found.")
        return

    conn = create_database()

    try:
        import_users(conn, records)
        display_users(conn)

    finally:
        conn.close()


if __name__ == "__main__":
    main()
