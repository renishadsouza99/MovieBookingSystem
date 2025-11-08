import tkinter as tk
from tkinter import messagebox, ttk, filedialog
import random
import os
import shutil

class MovieBookingApp:
    def __init__ (self, root):
        """Initialize the main application window and variables."""
        self.root = root
        self.root.title("🎬 CineMax - Movie Ticket Booking")
        self.root.geometry("1350x750")
        self.root.configure(bg="lightgray")  # Dark background color for login page

        # ------------------ Colors & Fonts ------------------
        self.bg_color = "#1a1a2e"      # Background color for main window
        self.panel_color = "#16213e"   # Color for side panels
        self.btn_color = "#e94560"     # Color for buttons
        self.text_color = "#f5f5f5"    # Text color
        self.font_big = ("Arial", 20, "bold")   # Font for titles
        self.font_normal = ("Arial", 12)       # Font for normal text


        # ------------------ User System ------------------
        self.current_user = None  # Logged-in user
        self.users = {}           # Dictionary to store users {username: password}
        self.bookings = {}        # Dictionary to store bookings {username: [bookings]}

        # ------------------ Seat Settings ------------------
        self.rows, self.cols = 6, 10           # Rows and columns of seats
        self.selected = set()                  # Currently selected seats
        # Randomly mark 10 seats as already booked
        self.booked = set(random.sample(
            [f"{chr(65 + r)}{c + 1}" for r in range(self.rows) for c in range(self.cols)], 10))
        self.seats = {}                        # Dictionary to store seat rectangles

        # ------------------ Movies and Showtimes ------------------
        self.movies = [
            {"title": "Su From So", "price": 250},
            {"title": "Sithare Zameen Par", "price": 220},
            {"title": "Coolie", "price": 200},
            {"title": "Joe", "price": 210},
        ]
        self.timings = ["10:00 AM", "2:00 PM", "7:00 PM"]  # Available showtimes
        self.selected_movie = self.movies[0]   # Default selected movie
        self.selected_time = self.timings[0]   # Default selected time

        # ------------------ Locations ------------------
        self.locations = ["Mangalore","Bangalore", "Mumbai", "Delhi", "Chennai", "Hyderabad"]
        self.selected_location = self.locations[0]  # Default selected location

        # ------------------ Bills Folder ------------------
        # Create a folder called 'Bills' in current working directory
        self.bills_folder = os.path.join(os.getcwd(), "Bills")
        os.makedirs(self.bills_folder, exist_ok=True)

        # Show login page initially
        self.create_login_page()

    # ---------------- LOGIN PAGE ----------------
    def create_login_page(self):
        """Create login UI page."""
        for w in self.root.winfo_children():
            w.destroy()  # Clear any existing widgets

        frame = tk.Frame(self.root, bg=self.bg_color)
        frame.pack(expand=True)

        tk.Label(frame, text="🎬 CineMax", font=("Arial", 32, "bold"),
                 fg=self.btn_color, bg=self.bg_color).pack(pady=20)

        tk.Label(frame, text="Login to Book Your Movie Tickets",
                 font=self.font_normal, fg=self.text_color, bg=self.bg_color).pack(pady=10)

        # Username input
        tk.Label(frame, text="Username", fg=self.text_color, bg=self.bg_color).pack(pady=(20, 5))
        self.username = tk.Entry(frame, font=self.font_normal, width=25)
        self.username.pack()

        # Password input
        tk.Label(frame, text="Password", fg=self.text_color, bg=self.bg_color).pack(pady=(20, 5))
        self.password = tk.Entry(frame, show="*", font=self.font_normal, width=25)
        self.password.pack()

        # Login button
        tk.Button(frame, text="Login", command=self.login, bg=self.btn_color, fg="white",
                  font=self.font_normal, width=20, cursor="hand2").pack(pady=10)

        # Register page button
        tk.Button(frame, text="Register", command=self.create_register_page, bg="gray", fg="white",
                  font=self.font_normal, width=20, cursor="hand2").pack(pady=10)

    def login(self):
        """Validate login credentials."""
        user, pwd = self.username.get(), self.password.get()
        if user in self.users and self.users[user] == pwd:
            self.current_user = user
            self.create_main_page()  # Move to main page
        else:
            messagebox.showerror("Error", "Invalid username or password")

    # ---------------- REGISTER PAGE ----------------
    def create_register_page(self):
        """Create registration UI page."""
        for w in self.root.winfo_children():
            w.destroy()  # Clear widgets

        frame = tk.Frame(self.root, bg=self.bg_color)
        frame.pack(expand=True)

        tk.Label(frame, text="📝 Register", font=("Arial", 28, "bold"),
                 fg=self.btn_color, bg=self.bg_color).pack(pady=20)

        # Username input
        tk.Label(frame, text="Choose Username", fg=self.text_color, bg=self.bg_color).pack(pady=(10, 5))
        self.reg_user = tk.Entry(frame, font=self.font_normal, width=25)
        self.reg_user.pack()

        # Password input
        tk.Label(frame, text="Choose Password", fg=self.text_color, bg=self.bg_color).pack(pady=(10, 5))
        self.reg_pass = tk.Entry(frame, show="*", font=self.font_normal, width=25)
        self.reg_pass.pack()

        # Register button
        tk.Button(frame, text="Register", command=self.register_user, bg=self.btn_color, fg="white",
                  font=self.font_normal, width=20, cursor="hand2").pack(pady=20)

        # Back to login button
        tk.Button(frame, text="Back to Login", command=self.create_login_page, bg="gray", fg="white",
                  font=self.font_normal, width=20, cursor="hand2").pack()

    def register_user(self):
        """Register a new user."""
        user, pwd = self.reg_user.get(), self.reg_pass.get()
        if user in self.users:
            messagebox.showerror("Error", "Username already exists!")
        elif not user or not pwd:
            messagebox.showerror("Error", "Enter username and password")
        else:
            self.users[user] = pwd
            self.bookings[user] = []
            messagebox.showinfo("Success", "Registration successful! Please login.")
            self.create_login_page()#redirect to login page

    # ---------------- MAIN PAGE ----------------
    def create_main_page(self):
        """Create the main booking page."""
        for w in self.root.winfo_children():
            w.destroy()

        # Header section with welcome and logout
        header = tk.Frame(self.root, bg=self.panel_color, height=60)
        header.pack(fill="x")
        tk.Label(header, text=f"Welcome, {self.current_user} 👋", font=self.font_normal,
                 bg=self.panel_color, fg=self.text_color).pack(side="left", padx=20, pady=15)
        tk.Button(header, text="Logout", command=self.create_login_page, bg=self.btn_color, fg="white",
                  font=("Arial", 10), cursor="hand2").pack(side="right", padx=20, pady=15)

        main = tk.Frame(self.root, bg=self.bg_color)
        main.pack(fill="both", expand=True, padx=20, pady=20)

        # ---------------- LEFT PANEL ----------------
        left = tk.Frame(main, bg=self.panel_color, width=280, padx=15, pady=15)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)

        # Movie selection
        tk.Label(left, text="🎥 Select Movie", font=self.font_big, fg=self.text_color,
                 bg=self.panel_color).pack(anchor="w", pady=10)
        movie_titles = [m["title"] for m in self.movies]
        self.movie_var = tk.StringVar(value=movie_titles[0])
        movie_box = ttk.Combobox(left, textvariable=self.movie_var, values=movie_titles,
                                 state="readonly", font=self.font_normal, width=10)
        movie_box.pack(pady=10)
        movie_box.bind("<<ComboboxSelected>>", self.change_movie)

        # Timing selection
        tk.Label(left, text="⏰ Select Timing", font=self.font_big, fg=self.text_color,
                 bg=self.panel_color).pack(anchor="w", pady=10)
        self.time_var = tk.StringVar(value=self.timings[0])
        time_box = ttk.Combobox(left, textvariable=self.time_var, values=self.timings,
                                state="readonly", font=self.font_normal, width=20)
        time_box.pack(pady=10)
        time_box.bind("<<ComboboxSelected>>", self.change_time)

        # Location selection
        tk.Label(left, text="📍Select Location", font=self.font_big, fg=self.text_color,
                 bg=self.panel_color).pack(anchor="w", pady=10)
        self.location_var = tk.StringVar(value=self.locations[0])
        location_box = ttk.Combobox(left, textvariable=self.location_var, values=self.locations,
                                    state="readonly", font=self.font_normal, width=20)
        location_box.pack(pady=10)
        location_box.bind("<<ComboboxSelected>>", self.change_location)

        # Display prices
        self.price_label = tk.Label(left, text=f"Price: Rs.{self.selected_movie['price']}/seat",
                                    font=self.font_normal, fg=self.text_color, bg=self.panel_color)
        self.price_label.pack(pady=5)
        self.total_label = tk.Label(left, text="Total: Rs.0 (0 seats)",
                                    font=("Arial", 14, "bold"), fg=self.btn_color, bg=self.panel_color)
        self.total_label.pack(pady=10)

        # Action buttons
        tk.Button(left, text="Confirm Booking", command=self.confirm, bg=self.btn_color,
                  fg="white", font=self.font_normal, width=20, cursor="hand2").pack(pady=5)
        tk.Button(left, text="Cancel Booking", command=self.cancel_booking, bg="orange",
                  fg="white", font=self.font_normal, width=20, cursor="hand2").pack(pady=5)
        tk.Button(left, text="Reset Seats", command=self.reset, bg="gray",
                  fg="white", font=self.font_normal, width=20, cursor="hand2").pack(pady=5)
        tk.Button(left, text="View Bill History", command=self.view_bill_history, bg="purple",
                  fg="white", font=self.font_normal, width=20, cursor="hand2").pack(pady=10)

        # ---------------- RIGHT PANEL (Seats Canvas) ----------------
        right = tk.Frame(main, bg="white", relief="ridge", bd=2)
        right.pack(side="right", fill="both", expand=True, padx=10)
        #screen bg and font color
        tk.Label(right, text="S C R E E N", bg="black", fg="white", font=("Arial", 12, "bold")).pack(fill="x", pady=5)
        self.canvas = tk.Canvas(right, bg="white")
        self.canvas.pack(fill="both", expand=True, pady=10)
        self.draw_seats()

    # ---------------- SEATS FUNCTIONS ----------------
    def draw_seats(self):
        """Draw the seats on canvas with colors based on availability."""
        self.canvas.delete("all")
        self.seats.clear()
        seat_size, spacing =40, 10 #75 20
        for r in range(self.rows):
            for c in range(self.cols):
                x, y = c * (seat_size + spacing) + 30, r * (seat_size + spacing) + 30
                seat_id = f"{chr(65 + r)}{c + 1}"
                color = "red" if seat_id in self.booked else "green"
                rect = self.canvas.create_rectangle(x, y, x + seat_size, y + seat_size,
                                                    fill=color, tags=seat_id)
                self.canvas.create_text(x + 20, y + 20, text=seat_id, tags=seat_id)
                self.seats[seat_id] = rect
                self.canvas.tag_bind(seat_id, "<Button-1>", lambda e, s=seat_id: self.toggle(s))

    def toggle(self, seat):
        """Select or deselect a seat."""
        if seat in self.booked:
            return
        if seat in self.selected:
            self.selected.remove(seat)
            self.canvas.itemconfig(self.seats[seat], fill="green")
        else:
            self.selected.add(seat)
            self.canvas.itemconfig(self.seats[seat], fill="yellow")
        self.update_total()

    def update_total(self):
        """Update total amount and seat price labels."""
        total = len(self.selected) * self.selected_movie["price"]
        self.total_label.config(text=f"Total: Rs.{total} ({len(self.selected)} seats)")
        self.price_label.config(text=f"Price: Rs.{self.selected_movie['price']}/seat")

    def reset(self):
        """Reset all selected seats."""
        for s in self.selected:
            self.canvas.itemconfig(self.seats[s], fill="green")
        self.selected.clear()
        self.update_total()

    def confirm(self):
        """Confirm booking and save bill."""
        if not self.selected:
            messagebox.showerror("Error", "Select at least one seat")
            return
        total = len(self.selected) * self.selected_movie["price"]
        for s in self.selected:
            self.booked.add(s)  # Mark seats as booked
        booking = {"movie": self.selected_movie["title"],
                   "time": self.selected_time,
                   "seats": list(self.selected),
                   "total": total,
                   "location": self.selected_location}
        self.bookings[self.current_user].append(booking)
        self.save_bill(booking)  # Save bill
        self.selected.clear()
        self.draw_seats()
        self.update_total()
        messagebox.showinfo("Success", "Booking Confirmed and Bill Saved!")

    def cancel_booking(self):
        """Cancel last booking."""
        if not self.bookings[self.current_user]:
            messagebox.showinfo("Info", "No bookings to cancel.")
            return
        last_booking = self.bookings[self.current_user].pop()
        for s in last_booking["seats"]:
            if s in self.booked:
                self.booked.remove(s)
        self.draw_seats()
        self.update_total()
        messagebox.showinfo("Cancelled", f"Your booking for {last_booking['movie']} at {last_booking['time']} has been cancelled.")

    def change_movie(self, event):
        """Update selected movie."""
        title = self.movie_var.get()
        for m in self.movies:
            if m["title"] == title:
                self.selected_movie = m
        self.update_total()

    def change_time(self, event):
        """Update selected showtime."""
        self.selected_time = self.time_var.get()

    def change_location(self, event):
        """Update selected location."""
        self.selected_location = self.location_var.get()

    # ---------------- BILL HISTORY -----------------
    def view_bill_history(self):
        """View previous bookings and allow download of bills."""
        history = self.bookings.get(self.current_user, [])
        if not history:
            messagebox.showinfo("Bill History", "No bookings yet.")
            return

        # Create new window
        win = tk.Toplevel(self.root)
        win.title(f"{self.current_user} - Bill History")
        win.geometry("600x400")
        win.configure(bg=self.bg_color)

        tk.Label(win, text="🧾 Bill History", font=self.font_big, fg=self.btn_color, bg=self.bg_color).pack(pady=10)

        frame = tk.Frame(win, bg=self.bg_color)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        canvas = tk.Canvas(frame, bg=self.bg_color)
        scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.bg_color)
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # List all bills with download option
        for i, b in enumerate(history, start=1):
            seats = ', '.join(b['seats'])
            tk.Label(scrollable_frame, text=f"{i}. Movie: {b['movie']} | Time: {b['time']} | Seats: {seats} | Location: {b['location']} | Total: Rs.{b['total']}",
                     bg=self.bg_color, fg="white", wraplength=400, justify="left").pack(anchor="w", pady=5)
            tk.Button(scrollable_frame, text="Download Bill", bg=self.btn_color, fg="white",
                      command=lambda b=b: self.download_bill(b), cursor="hand2").pack(anchor="e", pady=2)

    # ---------------- SAVE & DOWNLOAD BILL -----------------
    def save_bill(self, booking):
        """Save bill as a text file in Bills folder."""
        filename = f"{booking['movie'].replace(' ', '')}{booking['time'].replace(':','-').replace(' ', '')}_{self.current_user}.txt"
        file_path = os.path.join(self.bills_folder, filename)
        self.write_bill_file(file_path, booking)
        return file_path

    def write_bill_file(self, file_path, booking):
        """Write booking details into a text file."""
        seats = ', '.join(booking['seats'])
        with open(file_path, "w") as f:
            f.write("*************** CineMax Movie Ticket ***************\n")
            f.write(f"Username: {self.current_user}\n")
            f.write(f"Movie: {booking['movie']}\n")
            f.write(f"Time: {booking['time']}\n")
            f.write(f"Seats: {seats}\n")
            f.write(f"Total Amount: Rs.{booking['total']}\n")
            f.write("\n")

    def download_bill(self, booking):
        """Download a bill to a selected folder."""
        src_file = self.save_bill(booking)
        folder = filedialog.askdirectory(title="Select Folder to Save Bill")
        if not folder:
            return
        dest_file = os.path.join(folder, os.path.basename(src_file))
        shutil.copy(src_file, dest_file)
        messagebox.showinfo("Downloaded", f"Bill saved to:\n{dest_file}")


# ---------------- RUN THE APP ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = MovieBookingApp(root)
    root.mainloop()
