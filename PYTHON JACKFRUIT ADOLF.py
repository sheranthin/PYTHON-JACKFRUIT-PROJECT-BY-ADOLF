import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd
import datetime
import tkinter as tk
from tkinter import messagebox

# ---------------- BACKEND FUNCTIONS (UNCHANGED) ---------------- #

def current_price(TICKER_SYMBOL):
    stock_ticker = yf.Ticker(TICKER_SYMBOL)
    current_price = stock_ticker.info.get('currentPrice')

    if current_price:
        print("Current price:", current_price)
        return current_price
    else:
        print(f"Could not retrieve the current price for {TICKER_SYMBOL}.")
        return None


def plot_graph(TICKER, START_DATE, END_DATE):
    try:
        data = yf.download(TICKER, start=START_DATE, end=END_DATE)
        if data.empty:
            print(f"No data found for ticker {TICKER} between {START_DATE} and {END_DATE}.")
            messagebox.showerror("Error", "No historical data found for given range.")
        else:
            plt.figure(figsize=(10, 6))
            data['Close'].plot(
                title=f'{TICKER} Closing Price: {START_DATE} to {END_DATE}',
                color='blue'
            )
            plt.xlabel("Date")
            plt.ylabel("Closing Price (USD)")
            plt.grid(True, linestyle='--', alpha=0.7)
            plt.show()

    except Exception as e:
        print(f"An error occurred: {e}")
        messagebox.showerror("Error", str(e))

# ---------------- GUI SECTION (NEW CODE) ---------------- #

def fetch_price():
    ticker = entry_ticker.get().upper()
    if not ticker:
        messagebox.showwarning("Input Error", "Enter a ticker symbol.")
        return

    price = current_price(ticker)
    if price:
        label_price.config(text=f"Current Price: ${price}")
    else:
        label_price.config(text="Price not found.")


def fetch_graph():
    ticker = entry_ticker.get().upper()
    start = entry_start.get()
    end = entry_end.get()

    if not ticker or not start or not end:
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return

    plot_graph(ticker, start, end)


# ---------------- TKINTER WINDOW ---------------- #

root = tk.Tk()
root.title("Stock Price & Chart Viewer")
root.geometry("350x250")

# Ticker input
tk.Label(root, text="Ticker Symbol:").pack()
entry_ticker = tk.Entry(root, width=20)
entry_ticker.pack()

# Start date input
tk.Label(root, text="Start Date (YYYY-MM-DD):").pack()
entry_start = tk.Entry(root, width=20)
entry_start.pack()

# End date input
tk.Label(root, text="End Date (YYYY-MM-DD):").pack()
entry_end = tk.Entry(root, width=20)
entry_end.pack()

# Buttons
tk.Button(root, text="Get Current Price", command=fetch_price).pack(pady=5)
tk.Button(root, text="Show Historical Graph", command=fetch_graph).pack(pady=5)

# Price display
label_price = tk.Label(root, text="", font=("Arial", 12))
label_price.pack(pady=10)

root.mainloop()
