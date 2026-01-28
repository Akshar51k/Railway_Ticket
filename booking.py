from db import get_connection
from datetime import date

def book_ticket():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM trains")
    trains = cur.fetchall()

    if not trains:
        print("❌ No trains available")
        return

    for t in trains:
        print(f"ID:{t[0]} | {t[1]} | {t[2]} → {t[3]} | Seats:{t[5]}")

    train_id = int(input("Enter Train ID: "))

    cur.execute("SELECT available_seats FROM trains WHERE train_id=?", (train_id,))
    result = cur.fetchone()

    if not result or result[0] <= 0:
        print("❌ No seats available")
        return

    name = input("Passenger Name: ")
    age = int(input("Age: "))
    gender = input("Gender: ")

    cur.execute("""
    INSERT INTO passengers (name, age, gender)
    VALUES (?, ?, ?)
    """, (name, age, gender))

    passenger_id = cur.lastrowid
    seat_number = result[0]

    cur.execute("""
    INSERT INTO tickets (passenger_id, train_id, seat_number, booking_date)
    VALUES (?, ?, ?, ?)
    """, (passenger_id, train_id, seat_number, date.today()))

    cur.execute("""
    UPDATE trains SET available_seats = available_seats - 1
    WHERE train_id=?
    """, (train_id,))

    conn.commit()
    conn.close()

    print(f"🎫 Ticket booked successfully | Seat No: {seat_number}")
