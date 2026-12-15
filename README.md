# ☕ CafePro – Cafe Management System

CafePro is a cafe management application developed using Python, Streamlit, SQLite and Pandas. It provides a simple interface to manage cafe menu items, pricing and menu analytics.

## Features

- **Dashboard:** View total menu items, average price, highest price and category count.
- **Menu Management:** View, search and filter menu items.
- **Add Menu Items:** Add new products with categories, prices and descriptions.
- **Update Menu Items:** Modify existing menu details.
- **Delete Menu Items:** Remove menu entries with confirmation.
- **Duplicate Prevention:** Prevent duplicate menu entries within the same category.
- **Analytics:** Visualize category distribution and menu price comparisons.

## Tech Stack

- Python
- Streamlit
- SQLite
- Pandas

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/aadhishakochhar/CafePro.git
cd CafePro
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
streamlit run main.py
```

The application will open in your browser at `http://localhost:8501`.

## Database

CafePro uses SQLite for storing menu items. The database is initialized automatically when the application runs for the first time.

