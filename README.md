CineMax Movie Ticket Booking App

This project is a Python-based GUI application for booking movie tickets, built using Tkinter.
It provides a modern, user-friendly interface for users to register, log in, select movies, showtimes, and locations, choose seats, and manage their bookings and bills.

Features:
User Authentication: Register and log in securely. User data is stored in-memory for the session.
Movie & Showtime Selection: Choose from multiple movies and showtimes. Locations across major cities are supported.
Seat Selection: Interactive seat map with real-time availability. Booked seats are shown in red, available in green, and selected seats in yellow.
Booking Management: Confirm bookings, cancel the last booking, and reset seat selections easily.
Bill Generation & History: Each booking generates a bill saved as a text file in a local Bills folder. Users can view their bill history and download bills to any folder.
Modern UI: Clean layout with themed colors, icons, and responsive design.

How It Works:
Login/Register: Start by registering a new account or logging in.
Select Movie, Time, Location: Use dropdowns to pick your preferred movie, showtime, and location.
Choose Seats: Click on available seats to select them. The total price updates automatically.
Confirm Booking: Finalize your booking, which marks seats as booked and saves a bill.
Manage Bookings: Cancel your last booking or reset seat selections as needed.
View & Download Bills: Access your bill history and download bills for your records.

Requirements:
Python 3.x
Tkinter (standard with Python)
No external dependencies

Usage: 
Run the app with: python MovieBooking.py
or Use any IDE. For eg: Pycharm
