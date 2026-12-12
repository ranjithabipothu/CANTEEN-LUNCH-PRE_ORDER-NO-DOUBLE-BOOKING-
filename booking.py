import sqlite3
 
DB_NAME = "canteen.db"
SLOT_TIMES = ["12:00 PM", "12:30 PM", "01:00 PM", "01:30 PM"]
 
 
def connect():
    return sqlite3.connect(DB_NAME)
 
 
def create_table():
    con = connect()
    con.execute("""CREATE TABLE IF NOT EXISTS bookings (
        booking_id  INTEGER PRIMARY KEY AUTOINCREMENT,
        person_name TEXT NOT NULL,
        slot_date   TEXT NOT NULL,
        slot_time   TEXT NOT NULL,
        UNIQUE (slot_date, slot_time))""")
    con.commit()
    con.close()
 
 
def free_slots(slot_date):
    con = connect()
    rows = con.execute("SELECT slot_time FROM bookings WHERE slot_date = ?",
                       (slot_date,)).fetchall()

    con.close()
    booked = [r[0] for r in rows]
    return [t for t in SLOT_TIMES if t not in booked]
 
 
def book_slot(person_name, slot_date, slot_time):
    con = connect()
    try:
        cur = con.execute("INSERT INTO bookings (person_name, slot_date, slot_time) "
                          "VALUES (?, ?, ?)", (person_name, slot_date, slot_time))
        con.commit()
        return cur.lastrowid
    except sqlite3.IntegrityError:
        return None
    finally:
        con.close()
 
 
def my_bookings(person_name):
    con = connect()
    rows = con.execute("SELECT booking_id, slot_date, slot_time FROM bookings "
                       "WHERE person_name = ? ORDER BY slot_date, slot_time",
                       (person_name,)).fetchall()
    con.close()
    return rows

