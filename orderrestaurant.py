import tkinter as tk
from tkinter import ttk, messagebox

class Restaurant:
    def __init__(self, root):
        self.root = root
        root.title("restaurant mangement app")
        root.geometry("800x600")

        self.menu = {
            "FRIES":2,
            "BURGER":2,
            "PIZZA":3,
            "CHEESE BURGER":4,
            "DRINKS":1
        }

        self.rate = 82
        self.entries = {}
        self.labels = {}
        self.bg = tk.PhotoImage(file="Restaurant.png")
        tk.Label(root, image=self.bg).place(x=0, y=0)

        frame = tk.Frame(root)
        frame.place(relx = 0.5, rely=0.5, anchor="center")
        ttk.Label(frame, text="Restaurant Order Mangement",font=("Arial",20, "bold")).grid(row=0, columnspan=2, pady=10)
        for i, (item, price)in enumerate(self.menu.items(),1):
            label = ttk.Label(frame, text=f"{item}(${price}):")
            label.grid(row=i, column=0, padx=10, pady=5)
            self.labels[item]=label

            entry = ttk.Entry(frame, width=8)
            entry.grid(row=i, column=1)
            self.entries[item] = entry
        self.currency= tk.StringVar(value="USD")
        ttk.Label(frame, text="currency : ").grid(row=7, column=0)
        dropdown = ttk.Combobox(frame, textvariable=self.currency, values=["USD", "INR"],state="readonly")
        dropdown.grid(row=7, column=1)

        dropdown.bind("<<ComboboxSelected>>", self.update_prices)

        ttk.Button(

            frame, text="Place Order",

            command=self.place_order

        ).grid(row=8, columnspan=2, pady=10)

# Change currency

    def update_prices(self, event=None):

        symbol = "₹" if self.currency.get() == "INR" else "$"

        rate = self.rate if self.currency.get() == "INR" else 1

        for item, label in self.labels.items():

            price = self.menu[item] * rate

            label.config(text=f"{item} ({symbol}{price}):")

# Place order

    def place_order(self):

        total = 0

        summary = "Order Summary:\n"

        symbol = "₹" if self.currency.get() == "INR" else "$"

        rate = self.rate if self.currency.get() == "INR" else 1

        for item, entry in self.entries.items():

            quantity = entry.get()

            if quantity.isdigit():

                quantity = int(quantity)

                price = self.menu[item] * rate

                cost = quantity * price

                total += cost

                if quantity > 0:

                    summary += f"{item}: {quantity} x {symbol}{price} = {symbol}{cost}\n"

        if total > 0:

            summary += f"\nTotal Cost: {symbol}{total}"

            messagebox.showinfo("Order Placed", summary)

        else:

            messagebox.showerror("Error", "Please order at least one item.")

root = tk.Tk()

app = Restaurant(root)

root.mainloop()

        

