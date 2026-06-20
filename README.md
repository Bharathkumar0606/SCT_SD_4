# E-Commerce Product Scraper GUI

## Project Description

The E-Commerce Product Scraper GUI is a Python-based desktop application that extracts product information such as product names, prices, and ratings from an online e-commerce website. The application provides a user-friendly graphical interface built with Tkinter and stores the extracted data in a structured CSV file for further analysis.

This project demonstrates web scraping, GUI development, data processing, and file handling skills, making it suitable for a Software Development Intern role.

---

## Features

* Extract product names, prices, and ratings from an e-commerce website.
* User-friendly GUI built with Tkinter.
* Scrape Products button to fetch product data.
* Progress bar to indicate scraping activity.
* Display extracted products in a table.
* Export data to a CSV file.
* Error handling and popup notifications.
* Scrollable and organized data presentation.
* Structured data storage using Pandas.

---

## Technologies Used

* Python 3
* Tkinter
* Requests
* BeautifulSoup4
* Pandas

---

## Project Structure

```text
Ecommerce_Product_Scraper/
│
├── product_scraper_gui.py
├── products.csv
├── requirements.txt
├── README.md
└── screenshots/
    ├── home.png
    ├── table.png
    └── export.png
```

---

## Installation

Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas
```

---

## How to Run the Project

1. Clone or download the repository.
2. Open the project folder.
3. Open a terminal in the project directory.
4. Run the following command:

```bash
python product_scraper_gui.py
```

5. Click the **Scrape Products** button.
6. View the extracted product information in the table.
7. Click the **Export to CSV** button to save the data.

---

## Sample Output

| Product Name         | Price  | Rating |
| -------------------- | ------ | ------ |
| A Light in the Attic | £51.77 | Three  |
| Tipping the Velvet   | £53.74 | One    |
| Soumission           | £50.10 | One    |
| Sharp Objects        | £47.82 | Four   |

---

## Output File

The extracted product information is stored in:

```text
products.csv
```

Sample CSV format:

```csv
Product Name,Price,Rating
A Light in the Attic,£51.77,Three
Tipping the Velvet,£53.74,One
Soumission,£50.10,One
Sharp Objects,£47.82,Four
```

---

## Future Enhancements

* Multi-page scraping
* Search products by name
* Sort products by price and rating
* Export data to Excel (.xlsx)
* Store data in SQLite database
* Dark mode support
* Product image downloading
* Product filtering based on ratings
* Data visualization using Matplotlib

---

## Author

Your Name
