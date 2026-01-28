import sqlite3
from admin import add_train, view_trains
from booking import book_ticket
from cancel import cancel_ticket

def setup_database():
    conn = sqlite3.connect("railway.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS trains (
        train_id INTEGER PRIMARY KEY AUTOINCREMENT,
        train_name TEXT,
        source TEXT,
        destination TEXT,
        total_seats INTEGER,
        available_seats INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS passengers (
        passenger_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        gender TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS tickets (
        ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
        passenger_id INTEGER,
        train_id INTEGER,
        seat_number INTEGER,
        booking_date TEXT
    )
    """)

    conn.commit()
    conn.close()

def main():
    setup_database()

    while True:
        print("\n🚆 Railway Ticket Reservation System")
        print("1. Add Train (Admin)")
        print("2. View Trains")
        print("3. Book Ticket")
        print("4. Cancel Ticket")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_train()
        elif choice == "2":
            view_trains()
        elif choice == "3":
            book_ticket()
        elif choice == "4":
            cancel_ticket()
        elif choice == "5":
            print("👋 Thank you for using the system")
            break
        else:
            print("❌ Invalid choice")

# 🔥 THIS LINE IS CRITICAL
if __name__ == "__main__":
    main()
