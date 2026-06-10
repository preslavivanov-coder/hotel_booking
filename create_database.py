import sqlite3

conn = sqlite3.connect('hotel_booking.db')

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS rooms (
    room_id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_type TEXT,
    price REAL,
    availability TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    email TEXT,
    room_id INTEGER,
    check_in TEXT,
    check_out TEXT
)
""")

cursor.execute("""
INSERT INTO rooms (room_type,price,availability)
VALUES
('Single Room',80,'Available'),
('Double Room',120,'Available'),
('Deluxe Room',180,'Available'),
('Suite Room',250,'Available')
""")

conn.commit()
conn.close()

print("Database Created")