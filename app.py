from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)


def get_db_connection():
    conn = sqlite3.connect('hotel_booking.db')
    conn.row_factory = sqlite3.Row
    return conn


# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# View Rooms
@app.route('/rooms')
def rooms():

    conn = get_db_connection()

    rooms = conn.execute(
        "SELECT * FROM rooms"
    ).fetchall()

    conn.close()

    return render_template('rooms.html', rooms=rooms)


# Book Room
@app.route('/book', methods=['GET', 'POST'])
def book():

    conn = get_db_connection()

    if request.method == 'POST':

        customer_name = request.form['customer_name']
        email = request.form['email']
        room_id = request.form['room_id']
        check_in = request.form['check_in']
        check_out = request.form['check_out']

        conn.execute(
            """
            INSERT INTO bookings
            (customer_name,email,room_id,check_in,check_out)
            VALUES (?,?,?,?,?)
            """,
            (
                customer_name,
                email,
                room_id,
                check_in,
                check_out
            )
        )

        conn.execute(
            """
            UPDATE rooms
            SET availability='Booked'
            WHERE room_id=?
            """,
            (room_id,)
        )

        conn.commit()
        conn.close()

        return redirect(url_for('success'))

    rooms = conn.execute(
        """
        SELECT *
        FROM rooms
        WHERE availability='Available'
        """
    ).fetchall()

    conn.close()

    return render_template('booking.html', rooms=rooms)


# Success Page
@app.route('/success')
def success():
    return render_template('success.html')


# Cancel Booking
@app.route('/cancel', methods=['GET', 'POST'])
def cancel():

    if request.method == 'POST':

        booking_id = request.form['booking_id']

        conn = get_db_connection()

        booking = conn.execute(
            """
            SELECT room_id
            FROM bookings
            WHERE booking_id=?
            """,
            (booking_id,)
        ).fetchone()

        if booking:

            room_id = booking['room_id']

            conn.execute(
                """
                DELETE FROM bookings
                WHERE booking_id=?
                """,
                (booking_id,)
            )

            conn.execute(
                """
                UPDATE rooms
                SET availability='Available'
                WHERE room_id=?
                """,
                (room_id,)
            )

            conn.commit()
            conn.close()

            return render_template(
                "cancel_result.html",
                message="Booking Cancelled Successfully!"
            )

        conn.close()

        return render_template(
            "cancel_result.html",
            message="Booking ID Not Found"
        )

    return render_template('cancel.html')


# Check Availability
@app.route('/availability')
def availability():

    conn = get_db_connection()

    rooms = conn.execute(
        """
        SELECT *
        FROM rooms
        WHERE availability='Available'
        """
    ).fetchall()

    conn.close()

    return render_template(
        'availability.html',
        rooms=rooms
    )


if __name__ == '__main__':
    app.run(debug=True)