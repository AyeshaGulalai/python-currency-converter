import tkinter as tk
from tkinter import ttk, messagebox

# Currency exchange rates (sample rates against PKR)
exchange_rates = {
    "USD": 280,
    "EUR": 305,
    "GBP": 355,
    "SAR": 74,
    "AED": 76,
    "PKR": 1
}

# Currency conversion function
def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_currency = from_currency_box.get()
        to_currency = to_currency_box.get()

        if amount <= 0:
            messagebox.showerror("Error", "Please enter a positive amount.")
            return

        if not from_currency or not to_currency:
            messagebox.showerror("Error", "Please select both currencies.")
            return

        # Convert amount into PKR
        amount_in_pkr = amount * exchange_rates[from_currency]

        # Convert PKR into target currency
        converted_amount = amount_in_pkr / exchange_rates[to_currency]

        result_label.config(
            text=f"{amount:.2f} {from_currency} = {converted_amount:.2f} {to_currency}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid amount.")

# Clear function
def clear_fields():
    amount_entry.delete(0, tk.END)
    from_currency_box.set("")
    to_currency_box.set("")
    result_label.config(text="Converted amount will appear here")

# Create main window
root = tk.Tk()
root.title("Currency Converter")
root.geometry("450x450")
root.resizable(False, False)
root.configure(bg="#eaf2f8")

# Heading
heading = tk.Label(
    root,
    text="Currency Converter",
    font=("Arial", 22, "bold"),
    bg="#eaf2f8",
    fg="#154360"
)
heading.pack(pady=25)

# Amount label
amount_label = tk.Label(
    root,
    text="Enter Amount:",
    font=("Arial", 12),
    bg="#eaf2f8"
)
amount_label.pack(pady=5)

# Amount input
amount_entry = tk.Entry(root, font=("Arial", 13), justify="center")
amount_entry.pack(pady=8)

# Currency options
currencies = list(exchange_rates.keys())

# From currency
from_label = tk.Label(
    root,
    text="From Currency:",
    font=("Arial", 12),
    bg="#eaf2f8"
)
from_label.pack(pady=5)

from_currency_box = ttk.Combobox(
    root,
    values=currencies,
    state="readonly",
    font=("Arial", 12)
)
from_currency_box.pack(pady=5)

# To currency
to_label = tk.Label(
    root,
    text="To Currency:",
    font=("Arial", 12),
    bg="#eaf2f8"
)
to_label.pack(pady=5)

to_currency_box = ttk.Combobox(
    root,
    values=currencies,
    state="readonly",
    font=("Arial", 12)
)
to_currency_box.pack(pady=5)

# Convert button
convert_button = tk.Button(
    root,
    text="Convert",
    command=convert_currency,
    font=("Arial", 12, "bold"),
    bg="#2874a6",
    fg="white",
    width=15
)
convert_button.pack(pady=15)

# Result label
result_label = tk.Label(
    root,
    text="Converted amount will appear here",
    font=("Arial", 12, "bold"),
    bg="#eaf2f8",
    fg="#154360"
)
result_label.pack(pady=10)

# Clear button
clear_button = tk.Button(
    root,
    text="Clear",
    command=clear_fields,
    font=("Arial", 11),
    width=12
)
clear_button.pack(pady=5)

# Run application
root.mainloop()