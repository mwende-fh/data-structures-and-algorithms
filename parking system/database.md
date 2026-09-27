# Purpose of the Database
The database will store and manage information required by the modern parking system about the vehicles, parking slots, parking sessions, parking rates and payments.

The database will allow the system to:
   Record vehicles when they enter the parking area
   Track available and occupied parking slots
   Record entry and exit time
   Calculate parking duration and fees
   Store payment info
   Allow management to change parking rates
   Keep an auditable record of payments collected
   Generate administrative reports

The database will allow the system to retrieve and update information whenever a vehicle enters or exits the parking area.

## 1. Vehicle Table
FIELD                 DATA TYPE             DESCRIPTION
vehicle_id            integer               unique id for each vehicle
plate_number          string                vehicle's registration number/plate number
vehicle_type          string                type of vehicle such as car, van, motorcycle
owner's_name          string                name of the vehicle's owner
phone_number          string                owner's phone number


## 2. Parking slots Table
FIELD              DATA TYPE           DESCRIPTION        
slot_id            integer             unique id for each parking slot
slot_number        string              parking slot number such as A01, D03
status             string              shows whether slot is Available or Occupied


## 3. Parking Sessions Table
FIELD                   DATA TYPE          DESCRIPTION
session_id              integer            unique id for each parking session
vehicle_id              integer            identifies the vehicle usind the parking slot
slot_id                 integer            identifies the parking slot assigned to the vehicle
entry_time              DateTime           date and time when the vehicle enters
exit_time               DateTime           date and time when the vehicle left
duration                Integer            total parking duration
fee_due                 decimal            amount the vehicle needs to pay
session_status          string             shows whether the session is Active or Completed


## 4. Parking rates Table
FIELD                   DATA TYPE          DESCRIPTION
rate_id                 integer            unique id for each parking rate
vehicle_type            string             type of vehicle the rate applies to
rate_per_hour           decimal            parking charge per hour
effective_from          DateTime           date and time when the rate starts being used
effective_to            DateTime           date and time when the rate stops being used


## 5. Payments Table
FIELD                        DATA TYPE            DESCRIPTION
payment_id                   integer              unique id for each payment
session_id                   integer              identifies the parking session being paid for
amount_due                   decimal              total parking fee that must be paid
amount_paid                  decimal              amount actually paid by the customer
payment_method               string               method used to pay: m-pesa, cash, card
reference_number             string               transaction or payment reference number
payment_time                 DateTime             date and time when the payment was made
payment_status               string               shows whether the payment is Pending, Confirmed or Failed
change_amount                decimal              change returned to the customer when applicable


## 6. Payment Audit Records
The system will maintain an auditable record of all payments collected
Payment records will not be deleted when a parking session is completed
They will be retained so that management can review and verify collected revenue
The audit info will include:
     -Payment id
     -Parking session id
     -Amount due
     -Amount paid
     -Payment method
     -Payment reference number
     -Payment date and time
     -Payment status
     -Change given
These records can be used to prepare administrative and financial reports


## 7. Database Relationships
The tables in the database are connected to each other using unique IDs
  -One vehicle can have many parking sessions
  -One parking slot can be used by many parking sessions at different time
  -One parking session is assigned to one vehicle and one parking slot
  -One parking sessions can have a payment record
  -Parking ratees are applied according to the vehicle type and effective rate period


