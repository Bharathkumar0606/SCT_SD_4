import tkinter as tk
from tkinter import ttk, messagebox
import requests
from bs4 import BeautifulSoup
import pandas as pd

products_data = []


# Scrape Products
def scrape_products():
    global products_data

    progress.start()

    try:
        url = "https://books.toscrape.com/"
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        products_data = []

        # Clear old table data
        for row in tree.get_children():
            tree.delete(row)

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            name = book.h3.a["title"]
            price = book.find("p", class_="price_color").text
            rating = book.p["class"][1]

            products_data.append([name, price, rating])

            tree.insert("", "end", values=(name, price, rating))

        progress.stop()

        messagebox.showinfo(
            "Success",
            "Products scraped successfully!"
        )

    except Exception as e:
        progress.stop()
        messagebox.showerror(
            "Error",
            str(e)
        )


# Export CSV
def export_csv():
    if not products_data:
        messagebox.showwarning(
            "Warning",
            "No data available to export."
        )
        return

    df = pd.DataFrame(
        products_data,
        columns=["Product Name", "Price", "Rating"]
    )

    df.to_csv(
        "products.csv",
        index=False
    )

    messagebox.showinfo(
        "Success",
        "Data exported to products.csv"
    )


# Main Window
root = tk.Tk()
root.title("E-Commerce Product Scraper")
root.geometry("900x500")


# Buttons
scrape_button = tk.Button(
    root,
    text="Scrape Products",
    command=scrape_products,
    width=20
)
scrape_button.pack(pady=10)

export_button = tk.Button(
    root,
    text="Export to CSV",
    command=export_csv,
    width=20
)
export_button.pack(pady=5)


# Progress Bar
progress = ttk.Progressbar(
    root,
    orient="horizontal",
    mode="indeterminate",
    length=300
)
progress.pack(pady=10)


# Table
columns = ("Product Name", "Price", "Rating")

tree = ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=250)

tree.pack(fill="both", expand=True)

# Run application
root.mainloop()