 # Data Structures Used

## 1. Array — SlotArray

The parking system uses an array called `SlotArray` to represent the 20 parking slots.

The slots are arranged as follows:

- A01, A02, A03, A04, A05
- B01, B02, B03, B04, B05
- C01, C02, C03, C04, C05
- D01, D02, D03, D04, D05

Each position in the array stores information about a parking slot, such as its slot number and whether it is available or occupied.

For example:

`SlotArray[1] = A01 — Available`

`SlotArray[2] = A02 — Occupied`

The system can use the array to display the parking slots visually. Available slots are shown in green, while occupied slots are shown in red.

### Why an Array is Used

An array is suitable because the parking system has a fixed set of 20 physical parking slots. Each slot has a known position, making it easy for the system to access and update a particular slot.

Accessing an element in an array is also fast, with a time complexity of **0(1)** 
Simply put the computer canaccess a particular position in the array very quickly without having to search through all 20 slots   


## 2. Min-Heap — FreeSlotHeap

The system uses a Min-Heap called `FreeSlotHeap` to keep track of parking slots that are currently available.

When a vehicle enters the parking area, the system needs to find an available slot to assign to the vehicle.

The Min-Heap keeps the available slot numbers organized so that the lowest-numbered available slot can be selected first.

For example, if the available slots are:

A03, A01, B02, C01

the Min-Heap can select:

A01

first because it has the lowest slot number according to the system's slot ordering.

When a vehicle leaves, its slot becomes available again and is added back to the `FreeSlotHeap`.

### Why a Min-Heap is Used

A Min-Heap is useful because it allows the system to quickly select the next available slot according to priority.

It also allows a newly freed slot to be added back into the collection of available slots.

The main operations are:

- **Extract-min:** removes and returns the highest-priority (lowest-numbered) available slot.
- **Insert:** adds a newly available slot back into the heap.

These operations have a time complexity of **O(log N)**.


## 3. Hash Map / Dictionary — ActiveSessions

The system uses a Hash Map called `ActiveSessions` to store and quickly find vehicles that are currently parked.

The vehicle's plate number is used as the key for each active session.

Each active session stores information such as:

- Vehicle plate number
- Vehicle type
- Owner's name
- Owner's phone number
- Slot number
- Entry time
- Exit time
- Duration
- Fee due
- Amount paid
- Change
- Payment status
- Session status

For example:

`KDA123A → Session information`

When a vehicle wants to exit, the system uses its plate number to find its active session.

### Why a Hash Map is Used

A Hash Map is suitable because the system usually searches for a vehicle using its plate number. It can find the corresponding session quickly without checking every vehicle one by one.

The average time complexity for searching, adding, or removing an item in a Hash Map is **O(1)**.



## 4. Sorted List / Array — RateTable

The system uses a sorted list called `RateTable` to store the different parking fee levels.

The rates are arranged from the shortest parking duration to the longest.

For example:

| Maximum Duration | Fee |
|---|---:|
| 30 minutes | Ksh 0 |
| 2 hours | Ksh 50 |
| 4 hours | Ksh 100 |
| 6 hours | Ksh 300 |
| Over 6 hours | Ksh 500 |

When calculating a fee, the system checks the parking duration against the rate levels in order and selects the appropriate fee.

### Why a Sorted List is Used

There are only a small number of parking fee levels, so a sorted list is simple and suitable for storing them.

The rates can be stored in the database and loaded into the `RateTable`. This means that if management changes a price or adds a new rate, the rate information can be changed without changing the main fee-calculation logic



## 5. Relational Database Tables

The parking system uses a relational database to permanently store information about vehicles, parking slots, parking sessions, rates, and payments.

The main tables are:

- `Vehicles`
- `Slots`
- `Sessions`
- `Rates`
- `Payments`

The database allows information to be stored, retrieved, updated, and connected between different parts of the system.

For example, when a vehicle enters, its details are stored in the `Vehicles` table and its parking session is recorded in the `Sessions` table.

When the vehicle leaves, the session can be updated with the exit time, duration, fee, payment information, and completed status.

### Why a Relational Database is Used

A relational database is suitable because the parking system has different types of information that are related to each other.

It also provides permanent storage, meaning that the information is not lost when the application is closed.

The database can also be used to rebuild the in-memory data structures, such as the `SlotArray`, `FreeSlotHeap`, and `ActiveSessions`, when the system starts again.