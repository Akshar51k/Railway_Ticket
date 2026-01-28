from db import get_connection

def cancel_ticket():
    conn = get_connection()
    cur = conn.cursor()

    ticket_id = int(input("Enter Ticket ID: "))

    cur.execute("SELECT train_id FROM tickets WHERE ticket_id=?", (ticket_id,))
    result = cur.fetchone()

    if not result:
        print("❌ Ticket not found")
        return

    train_id = result[0]

    cur.execute("DELETE FROM tickets WHERE ticket_id=?", (ticket_id,))
    cur.execute("""
    UPDATE trains SET available_seats = available_seats + 1
    WHERE train_id=?
    """, (train_id,))

    conn.commit()
    conn.close()
    print("✅ Ticket cancelled successfully")
