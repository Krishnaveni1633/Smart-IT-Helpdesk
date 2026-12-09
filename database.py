import sqlite3


# Connect to SQLite database
def connect_db():
    conn = sqlite3.connect("database/helpdesk.db")
    return conn


# Create tickets table
def create_table():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT DEFAULT 'Open'
        )
    """)

    conn.commit()
    conn.close()


# Insert a new ticket
def insert_ticket(name, email, category, priority, description):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tickets
        (name, email, category, priority, description)
        VALUES (?, ?, ?, ?, ?)
    """, (name, email, category, priority, description))

    conn.commit()
    conn.close()


# Retrieve all tickets
def get_all_tickets():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tickets")

    tickets = cursor.fetchall()

    conn.close()

    return tickets
def update_ticket_status(ticket_id, new_status):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tickets
        SET status = ?
        WHERE id = ?
    """, (new_status, ticket_id))

    conn.commit()
    conn.close()
def delete_ticket(ticket_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tickets WHERE id = ?",
        (ticket_id,)
    )

    conn.commit()
    conn.close()