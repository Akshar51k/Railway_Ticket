from db import get_connection

def add_train():
    conn = get_connection()
    cur = conn.cursor()

    name = input("Train Name: ")
    source = input("Source: ")
    destination = input("Destination: ")
    seats = int(input("Total Seats: "))

    cur.execute("""
    INSERT INTO trains (train_name, source, destination, total_seats, available_seats)
    VALUES (?, ?, ?, ?, ?)
    """, (name, source, destination, seats, seats))

    conn.commit()
    conn.close()
    print("✅ Train added successfully")

def view_trains():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM trains")
    trains = cur.fetchall()

    if not trains:
        print("❌ No trains available")
    else:
        print("\n--- Available Trains ---")
        for t in trains:
            print(f"ID:{t[0]} | {t[1]} | {t[2]} → {t[3]} | Seats:{t[5]}/{t[4]}")

    conn.close()
