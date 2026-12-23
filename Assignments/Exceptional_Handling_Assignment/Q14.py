# Q14. Thread-safe ticket booking

# Create a TicketBooking class.
# - Total available tickets = 10.
# - Create 20 customer threads.
# - Each customer attempts to book one ticket.
# - Only 10 customers should successfully book tickets.
# Use Lock.



from threading import Thread, Lock


class TicketBooking:

    def __init__(self):
        self.tickets = 10
        self.lock = Lock()

    def book_ticket(self):

        self.lock.acquire()

        if self.tickets > 0:
            self.tickets -= 1
            print("Ticket booked!")
        else:
            print("Tickets not available!")

        self.lock.release()


booking = TicketBooking()

for i in range(20):
    t = Thread(target=booking.book_ticket)
    t.start()