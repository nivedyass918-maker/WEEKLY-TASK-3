# ONLINE TICKET BOOKING

def ticket_booking():
    seats = 50

    while seats > 0:
        try:
            print("\nAvailable Seats:", seats)
            tickets = input("Enter number of tickets (or type 'exit'): ")

            if tickets.lower() == "exit":
                print("Booking closed.")
                break

            tickets = int(tickets)

            if tickets <= 0:
                raise ValueError("Tickets must be greater than zero.")

            if tickets > seats:
                raise Exception("Not enough seats available.")

            seats -= tickets
            print("Booking successful!")
            print("Remaining Seats:", seats)

        except ValueError as ve:
            print("Invalid Input:", ve)

        except Exception as e:
            print("Error:", e)

    if seats == 0:
        print("All seats are booked!")

ticket_booking()