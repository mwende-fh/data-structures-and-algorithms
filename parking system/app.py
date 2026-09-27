from datetime import datetime
import sqlite3
import os
from flask import Flask, render_template, request
DATABASE_FILE = os.path.join(
    os.path.dirname(os.path.abspath
        (__file__)), 
    "eazzypark.db"
)
app = Flask(__name__)

#================================
# EAZZY PARKING SYSTEM
#================================

TOTAL_SLOTS = 20
FREE_MINUTES = 30
CHARGE_INTERVAL_MINUTES = 30
RATE_PER_INTERVAL = 50

slots = [
    "A01", "A02", "A03", "A04", "A05", 
    "B01", "B02", "B03", "B04", "B05",
    "C01", "C02", "C03", "C04", "C05",
    "D01", "D02", "D03", "D04", "D05",
]

parking_records = {}
parking_history = []

def display_slots():
    print("\n======= PARKING SLOT AVAILABILITY=======:")
    for slot in slots:
        if slot in parking_records:
            print(f"🔴 {slot} - OCCUPIED")
        else:
            print(f"🟢 {slot} - AVAILABLE")

available_slots = TOTAL_SLOTS - len(parking_records)
print(f"\nAvailable slots : {available_slots}/{TOTAL_SLOTS}")
print(f"====================================\n")

def vehicle_entry():
    print("\n======= VEHICLE ENTRY =======")       

    vehicle_type = input("Enter vehicle type: ") 
    plate_number = input("Enter vehicle plate number: ")

    for record in parking_records.values():
        if record["plate_number"].upper() == plate_number.upper():
            print("\nVehicle {plate_number} is already parked!")
            return

    owner_name = input("Enter owner name: ")
    phone_number = input("Enter phone number: ")
        
    print("\nAvailable slots:")

    for slot in slots:
        if slot not in parking_records:
            print(f"🟢 {slot} - AVAILABLE")

    while True:
        slot_number = input("\nChoose an available slot: ").upper()

        if slot_number not in slots:
            print("Invalid slot number! Please choose a slot from the list.")
            continue

        if slot_number in parking_records:
            print("Slot is already occupied! Please choose another slot.")
            continue

        break
    

    entry_time = datetime.now()

    parking_records[slot_number] = {
    "vehicle_type": vehicle_type,
    "plate_number": plate_number,
    "owner_name": owner_name,
    "phone_number": phone_number,
    "entry_time": entry_time
    }

    save_vehicle_to_database(
        vehicle_type, 
        plate_number,
        owner_name, 
        phone_number
          )

    save_parking_session(
        plate_number,
        slot_number, 
        entry_time
        )

    update_slot_status(slot_number, "Occupied")

    print(f"\nVehicle {plate_number} has been parked in slot {slot_number}.")
    print(f"Entry time: {entry_time.strftime('%Y-%m-%d %H:%M:%S')}")


def vehicle_exit():
    print("\n======= VEHICLE EXIT =======")

    plate_number = input("Enter vehicle plate number: ")

    found_slot = None

    for slot, record in parking_records.items():
        if record["plate_number"].upper() == plate_number.upper():
            found_slot = slot
            break

    if found_slot is None:
        print("Vehicle not found!")
        return

    record = parking_records[found_slot]
    exit_time = datetime.now()

    duration = exit_time - record["entry_time"]
    total_minutes = duration.total_seconds() / 60

    if total_minutes <= FREE_MINUTES:
        fee = 0
    else:
        extra_periods = int(
            (total_minutes - FREE_MINUTES + CHARGE_INTERVAL_MINUTES - 1) // CHARGE_INTERVAL_MINUTES
            )
        fee = extra_periods * RATE_PER_INTERVAL

    print("\n======= PARKING RECEIPT =======")
    print(f"Vehicle plate:{record['plate_number']}")
    print(f"Vehicle type: {record['vehicle_type']}")
    print(f"Slot number: {found_slot}")
    print(f"Owner name: {record['owner_name']}")
    print(f"Entry Time: {record['entry_time'].strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Exit Time: {exit_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Duration: {int(total_minutes)} minutes")
    print(f"Parking Fee (Amount to pay): Ksh {fee}")

    payment_method = input(
        "\nEnter payment method (Cash/Card/M-Pesa): "
        )

    reference_number = input(
        "Enter payment reference number: "
        )

    amount_paid = float(input(
        "Enter amount paid: Ksh "
        ))

    save_payment(
       record['plate_number'],
        fee,
        amount_paid,
        payment_method,
        reference_number,
        exit_time
    )

    parking_history.append({
        "vehicle_type": record["vehicle_type"],
        "plate_number": record["plate_number"],
        "owner_name": record["owner_name"],
        "phone_number": record["phone_number"],
        "slot_number": found_slot,
        "entry_time": record["entry_time"],
        "exit_time": exit_time,
        "duration_minutes": int(total_minutes),
        "fee_paid": fee
    })

    complete_parking_session(
        record["plate_number"],
        exit_time,
        int(total_minutes),
        fee
    )

    update_slot_status(found_slot, "Available")

    del parking_records[found_slot]

    print(f"\nVehicle {plate_number} has exited.")
    print(f"Slot {found_slot} is now available.")

def view_history():
    print("\n======= PARKING HISTORY =======")

    if not parking_history:
        print("No completed parking records available.")
        return

    for record in parking_history:
        print(f"\nVehicle plate: {record['plate_number']}")
        print(f"Vehicle type: {record['vehicle_type']}")
        print(f"Slot number: {record['slot_number']}")
        print(f"Owner name: {record['owner_name']}")
        print(f"Phone number: {record['phone_number']}")
        print(f"Entry Time: {record['entry_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Exit Time: {record['exit_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Duration: {record['duration_minutes']} minutes")
        print(f"Parking Fee Paid: Ksh {record['fee_paid']}")
        print("====================================")


def change_parking_settings():
    global FREE_MINUTES
    global CHARGE_INTERVAL_MINUTES
    global RATE_PER_INTERVAL

    print("\n============ PARKING SETTINGS ============")

    print(f"Current free period: {FREE_MINUTES} minutes")
    print(f"Current charge interval: {CHARGE_INTERVAL_MINUTES} minutes")
    print(f"Current rate per interval: Ksh {RATE_PER_INTERVAL}")

    new_free = input("\nEnter new free period in minutes: ")
    new_interval = input("Enter new charge interval in minutes: ")
    new_rate = input("Enter new rate per interval: ")

    if not new_free.isdigit() or not new_interval.isdigit() or not new_rate.isdigit():
        print("\nInvalid input! Please enter numeric values only.")
        return  

    new_free = int(new_free)
    new_interval = int(new_interval)    
    new_rate = int(new_rate)

    if new_free < 0 or new_interval <= 0 or new_rate < 0:
        print("\nInvalid settings! Please enter positive values only.")
        return

    FREE_MINUTES = new_free
    CHARGE_INTERVAL_MINUTES = new_interval
    RATE_PER_INTERVAL = new_rate

    print("\nParking settings updated successfully!")


def create_database():
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicles (
            vehicle_id INTEGER PRIMARY KEY AUTOINCREMENT,
            plate_number TEXT UNIQUE NOT NULL,
            vehicle_type TEXT NOT NULL,
            owner_name TEXT NOT NULL,
            phone_number TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS parking_slots (
        slot_id INTEGER PRIMARY KEY AUTOINCREMENT,
        slot_number TEXT UNIQUE NOT NULL,
        status TEXT NOT NULL  
        )  
     """) 

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS parking_sessions (
            session_id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_id INTEGER NOT NULL,
            slot_id INTEGER NOT NULL,
            entry_time TEXT NOT NULL,
            exit_time TEXT,
            duration_minutes INTEGER,
            fee_due REAL,
            FOREIGN KEY (vehicle_id) REFERENCES vehicles(vehicle_id),
            FOREIGN KEY (slot_id) REFERENCES parking_slots(slot_id)
            )
      """) 

    cursor.execute("PRAGMA table_info(parking_sessions)")
    columns = [column[1] for column in cursor.fetchall()]

    if "session_status" not in columns:
        cursor.execute("""
            ALTER TABLE parking_sessions
            ADD COLUMN session_status TEXT DEFAULT 'active'
        """)

    if "exit_time" not in columns:
        cursor.execute("""
            ALTER TABLE parking_sessions
            ADD COLUMN exit_time TEXT
        """)

    if "duration" not in columns:
        cursor.execute("""
            ALTER TABLE parking_sessions
            ADD COLUMN duration INTEGER
        """)

    if "fee_due" not in columns:
        cursor.execute("""
            ALTER TABLE parking_sessions
            ADD COLUMN fee_due REAL
        """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS parking_rates (
            rate_id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_type TEXT NOT NULL,
            free_minutes INTEGER NOT NULL,
            charge_interval_minutes INTEGER NOT NULL,
            rate_per_interval REAL NOT NULL,
            effective_from TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            amount_due REAL NOT NULL,
            amount_paid REAL NOT NULL,
            payment_method TEXT NOT NULL,
            reference_number TEXT,
            payment_time TEXT NOT NULL,
            payment_status TEXT NOT NULL,
            change_amount REAL NOT NULL,
            FOREIGN KEY (session_id) REFERENCES parking_sessions(session_id)
        )
    """)

    connection.commit()
    connection.close()


def save_vehicle_to_database(vehicle_type, plate_number, owner_name, phone_number):
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO vehicles
          (plate_number, vehicle_type, owner_name, phone_number)
        VALUES (?, ?, ?, ?)
    """, (plate_number, vehicle_type, owner_name, phone_number))

    connection.commit()
    connection.close()

def save_parking_session(plate_number, slot_number, entry_time):
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT vehicle_id FROM vehicles WHERE plate_number = ?",
        (plate_number,)
    )
    vehicle = cursor.fetchone()

    cursor.execute(
        "SELECT slot_id FROM parking_slots WHERE slot_number = ?",
        (slot_number,)
    )
    slot = cursor.fetchone()

    if vehicle and slot:
        cursor.execute("""
            INSERT INTO parking_sessions
            (vehicle_id, slot_id, entry_time, session_status)
            VALUES (?, ?, ?, ?)
        """, (
            vehicle[0],
              slot[0], 
              entry_time.strftime('%Y-%m-%d %H:%M:%S'), 
              "active"))

    connection.commit()
    connection.close()


def initialize_parking_slots():
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    for slot in slots:
        cursor.execute("""
            INSERT OR IGNORE INTO parking_slots 
            (slot_number, status)
            VALUES (?, ?)
        """,
         (slot, "available")
         )

    connection.commit()
    connection.close()


def update_slot_status(slot_number, status):
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE parking_slots
        SET status = ?
        WHERE slot_number = ?
    """, (status, slot_number))

    connection.commit()
    connection.close()


def complete_parking_session(plate_number, exit_time, duration, fee):
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE parking_sessions
        SET exit_time = ?,
            duration = ?, 
            fee_due = ?, 
            session_status = ?
        WHERE vehicle_id = (
            SELECT vehicle_id  
            FROM vehicles 
            WHERE plate_number = ?
        )
        AND session_status = 'active'
    """, (
        exit_time.strftime('%Y-%m-%d %H:%M:%S'), 
        duration,
        fee, "completed", 
        plate_number
        ))

    connection.commit()
    connection.close()


def save_payment(
        plate_number,
        amount_due,
        amount_paid,
        payment_method,
        reference_number,
        payment_time
        ):

    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT session_id
        FROM parking_sessions
        WHERE vehicle_id = (
            SELECT vehicle_id
            FROM vehicles
            WHERE plate_number = ?
        )
        AND session_status = 'Completed'
        ORDER BY session_id DESC    
        LIMIT 1
    """, (plate_number,))

    session = cursor.fetchone()

    if session:
        change_amount = amount_paid - amount_due

        cursor.execute("""
            INSERT INTO payments
            (
            session_id, 
            amount_due, 
            amount_paid, 
            payment_method,
            reference_number, 
            payment_time,
            payment_status,
            change_amount
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            session[0],
            amount_due,
            amount_paid,
            payment_method,
            reference_number,
            payment_time.strftime('%Y-%m-%d %H:%M:%S'),
            "Paid",
            change_amount
        ))

    connection.commit()
    connection.close()


def view_database_history():
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT 
            vehicles.plate_number,
            vehicles.vehicle_type,
            parking_slots.slot_number,
            parking_sessions.entry_time,
            parking_sessions.exit_time,
            parking_sessions.duration,
            parking_sessions.fee_due,
            parking_sessions.session_status
        FROM parking_sessions 
        JOIN vehicles 
          ON parking_sessions.vehicle_id = vehicles.vehicle_id
        JOIN parking_slots
            ON parking_sessions.slot_id = parking_slots.slot_id
        ORDER BY parking_sessions.session_id DESC
    """)

    history = cursor.fetchall()
    connection.close()

    print("\n======= PARKING HISTORY =======")

    if not history:
        print("No parking history found.")
        return

    for record in history:
        print("----------------------")
        print(f"Plate Number : {record[0]}")
        print(f"Vehicle type): {record[1]}")
        print(f"Slot Number : {record[2]}")
        print(f"Entry Time : {record[3]}")
        print(f"Exit Time : {record[4]}")
        print(f"Duration : {record[5]} minutes")
        print(f"Fee : Ksh {record[6]}")
        print(f"Status : {record[7]}")

    print("----------------------")


def main():
    while True:
        print("\n======= EAZZY PARKING SYSTEM =======")
        print("1. View parking slots")
        print("2. Vehicle entry")
        print("3. Vehicle exit")
        print("4. View parking history")
        print("5. Change parking settings")
        print("6. Exit system")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            display_slots()
        elif choice == "2":
            vehicle_entry()
        elif choice == "3":
            vehicle_exit()
        elif choice == "4":
            view_database_history()
        elif choice == "5":
            change_parking_settings()
        elif choice == "6":
            print("\nThank you for using EAZZY PARKING SYSTEM!")
            break
        else:
            print("\nInvalid choice! Please try again.")

@app.route("/")
def home():
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT slot_number, status
        FROM parking_slots
        ORDER BY slot_id
    """)

    slot_data = cursor.fetchall()
    connection.close()

    return render_template(
        "index.html",
        slots=slot_data
    )

@app.route("/vehicle-entry", methods=["POST"])

def web_vehicle_entry():

    vehicle_type = request.form["vehicle_type"]
    plate_number = request.form["plate_number"].upper()
    owner_name = request.form["owner_name"]
    phone_number = request.form["phone_number"]
    slot_number = request.form["slot_number"].upper()

    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    # Check if vehicle is already parked
    cursor.execute("""
        SELECT vehicles.vehicle_id
        FROM vehicles
        JOIN parking_sessions
        ON vehicles.vehicle_id = parking_sessions.vehicle_id
        WHERE vehicles.plate_number = ?
        AND parking_sessions.session_status = 'active'
    """, (plate_number,))

    existing_vehicle = cursor.fetchone()

    if existing_vehicle:
        connection.close()
        return f"""
        <h2>Vehicle Already Parked</h2>
        <p>Vehicle {plate_number} is already parked.</p>
        <a href="/">Return to Easy Park</a>
        """

    # Check if slot is occupied
    cursor.execute("""
        SELECT status
        FROM parking_slots
        WHERE slot_number = ?
    """, (slot_number,))

    slot = cursor.fetchone()

    if not slot:
        connection.close()
        return """
        <h2>Invalid Slot</h2>
        <p>The selected parking slot does not exist.</p>
        <a href="/">Return to Easy Park</a>
        """

    if slot[0].lower() == "occupied":
        connection.close()
        return f"""
        <h2>Slot Occupied</h2>
        <p>Slot {slot_number} is already occupied.</p>
        <a href="/">Choose another slot</a>
        """

    # Add vehicle
    cursor.execute("""
        INSERT INTO vehicles
        (plate_number, vehicle_type, owner_name, phone_number)
        VALUES (?, ?, ?, ?)
    """, (
        plate_number,
        vehicle_type,
        owner_name,
        phone_number
    ))

    vehicle_id = cursor.lastrowid

    # Get slot ID
    cursor.execute("""
        SELECT slot_id
        FROM parking_slots
        WHERE slot_number = ?
    """, (slot_number,))

    slot_id = cursor.fetchone()[0]

    entry_time = datetime.now()

    # Create parking session
    cursor.execute("""
        INSERT INTO parking_sessions
        (vehicle_id, slot_id, entry_time, session_status)
        VALUES (?, ?, ?, 'active')
    """, (
        vehicle_id,
        slot_id,
        entry_time.strftime("%Y-%m-%d %H:%M:%S")
    ))

    # Mark slot occupied
    cursor.execute("""
        UPDATE parking_slots
        SET status = 'Occupied'
        WHERE slot_number = ?
    """, (slot_number,))

    connection.commit()
    connection.close()

    return f"""
    <h2>Vehicle Parked Successfully!</h2>

    <p><strong>Plate Number:</strong> {plate_number}</p>
    <p><strong>Vehicle Type:</strong> {vehicle_type}</p>
    <p><strong>Owner:</strong> {owner_name}</p>
    <p><strong>Slot:</strong> {slot_number}</p>
    <p><strong>Entry Time:</strong> {entry_time.strftime("%Y-%m-%d %H:%M:%S")}</p>

    <br>

    <a href="/">Return to Easy Park</a>
    """


@app.route("/vehicle-exit", methods=["POST"])
def web_vehicle_exit():

    plate_number = request.form["plate_number"].strip().upper()

    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            vehicles.vehicle_id,
            vehicles.vehicle_type,
            vehicles.owner_name,
            vehicles.phone_number,
            parking_sessions.session_id,
            parking_sessions.entry_time,
            parking_slots.slot_number
        FROM vehicles
        JOIN parking_sessions
            ON vehicles.vehicle_id = parking_sessions.vehicle_id
        JOIN parking_slots
            ON parking_sessions.slot_id = parking_slots.slot_id
        WHERE vehicles.plate_number = ?
        AND parking_sessions.session_status = 'active'
    """, (plate_number,))

    record = cursor.fetchone()

    if not record:
        connection.close()

        return """
        <h2>Vehicle Not Found</h2>
        <p>No active parking session was found for this vehicle{plate_number}.</p>
        <a href="/">Return to Easy Park</a>
        """

    vehicle_type = record[1]
    owner_name = record[2]
    phone_number = record[3]
    session_id = record[4]
    entry_time_text = record[5]
    slot_number = record[6]

    entry_time = datetime.strptime(
        entry_time_text,
        "%Y-%m-%d %H:%M:%S"
    )

    exit_time = datetime.now()

    duration = exit_time - entry_time
    total_minutes = int(duration.total_seconds() / 60)

    if total_minutes <= FREE_MINUTES:
        fee = 0
    else:
        extra_periods = int(
            (total_minutes - FREE_MINUTES
             + CHARGE_INTERVAL_MINUTES - 1)
            // CHARGE_INTERVAL_MINUTES
        )

        fee = extra_periods * RATE_PER_INTERVAL

    connection.close()

    return render_template(
        "receipt.html",
        plate_number=plate_number,
        vehicle_type=vehicle_type,
        owner_name=owner_name,
        phone_number=phone_number,
        session_id=session_id,
        slot_number=slot_number,
        entry_time=entry_time_text,
        exit_time=exit_time.strftime("%Y-%m-%d %H:%M:%S"),
        duration=total_minutes,
        fee=fee,
    )

@app.route("/complete-payment", methods=["POST"])
def complete_payment():

    session_id = int(request.form["session_id"])
    plate_number = request.form["plate_number"]
    slot_number = request.form["slot_number"]
    duration = int(request.form["duration"])
    fee = float(request.form["fee"])

    payment_method = request.form["payment_method"]
    reference_number = request.form["reference_number"]
    amount_paid = float(request.form["amount_paid"])

    if amount_paid < fee:
        return f"""
        <h2>Payment Error<h2>

        <p>
        Amount paid is less than the amount due.
        </p>

        <p>
        Amount due: Ksh{fee}
        </p>

        <p>
        Amount paid: Ksh {amount_paid}
        </p>

        <a href="/">Return to Eazzy Park</a>
        """

    change_amount = amount_paid - fee
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    exit_time = datetime.now()

    cursor.execute("""
        UPDATE parking_sessions
        SET exit_time = ?,
            duration = ?,
            fee_due = ?,
            session_status = 'completed'
        WHERE session_id = ?
        """,(
            exit_time.strftime("%Y-%m-%d %H:%M:%S"),
            duration,
            fee,
            session_id
        ))

    cursor.execute("""
       UPDATE parking_slots
       SET status =  'Available'
       WHERE slot_number = ?
       """, (slot_number,))

    cursor.execute("""
        INSERT INTO payments
        (
           session_id,
           amount_due,
           amount_paid,
           payment_method,
           reference_number,
           payment_time,
           payment_status,
           change_amount
           )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,(
            session_id,
            fee,
            amount_paid,
            payment_method,
            reference_number,
            exit_time.strftime("%Y-%m-%d %H:%M:%S"),
            "Paid",
            change_amount
        ))

    connection.commit()
    connection.close()

    return f"""
 <h2>Payment Successful</h2>

 <h3>Easy Park</h3>

 <p><strong>Vehicle:</strong> {plate_number}</p>
 <p><strong>Slot:</strong> {slot_number}</p>
 <p><strong>Amount Due:</strong> KSh {fee}</p>
 <p><strong>Amount Paid:</strong> KSh {amount_paid}</p>
 <p><strong>Payment Method:</strong> {payment_method}</p>
 <p><strong>Reference:</strong> {reference_number}</p>
 <p><strong>Change:</strong> KSh {change_amount}</p>

 <h3>Vehicle exit completed successfully.</h3>

 <a href="/">Return to Easy Park</a>
"""

@app.route("/history")
def web_history():

    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            vehicles.plate_number,
            vehicles.vehicle_type,
            vehicles.owner_name,
            parking_slots.slot_number,
            parking_sessions.entry_time,
            parking_sessions.exit_time,
            parking_sessions.duration,
            parking_sessions.fee_due,
            parking_sessions.session_status
        FROM parking_sessions
        JOIN vehicles
            ON parking_sessions.vehicle_id = vehicles.vehicle_id
        JOIN parking_slots
            ON parking_sessions.slot_id = parking_slots.slot_id
        ORDER BY parking_sessions.session_id DESC
    """)

    history = cursor.fetchall()

    connection.close()

    return render_template(
        "history.html",
        history=history
    )



if __name__ == "__main__":
    create_database()
    initialize_parking_slots()
    app.run(debug=True)