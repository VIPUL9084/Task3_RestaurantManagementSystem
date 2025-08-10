📂 Folder: Task3_RestaurantManagementSystem
1️⃣ app.py
python
Copy
Edit
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Database setup
def init_db():
    conn = sqlite3.connect("restaurant.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS menu (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL
                )''')
    c.execute('''CREATE TABLE IF NOT EXISTS orders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    item_id INTEGER,
                    quantity INTEGER,
                    FOREIGN KEY (item_id) REFERENCES menu(id)
                )''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    conn = sqlite3.connect("restaurant.db")
    c = conn.cursor()
    c.execute("SELECT * FROM menu")
    menu_items = c.fetchall()
    conn.close()
    return render_template('index.html', menu=menu_items)

@app.route('/add_item', methods=['POST'])
def add_item():
    name = request.form['name']
    price = request.form['price']
    conn = sqlite3.connect("restaurant.db")
    c = conn.cursor()
    c.execute("INSERT INTO menu (name, price) VALUES (?, ?)", (name, price))
    conn.commit()
    conn.close()
    return redirect(url_for('home'))

@app.route('/place_order', methods=['POST'])
def place_order():
    item_id = request.form['item_id']
    quantity = request.form['quantity']
    conn = sqlite3.connect("restaurant.db")
    c = conn.cursor()
    c.execute("INSERT INTO orders (item_id, quantity) VALUES (?, ?)", (item_id, quantity))
    conn.commit()
    conn.close()
    return redirect(url_for('orders'))

@app.route('/orders')
def orders():
    conn = sqlite3.connect("restaurant.db")
    c = conn.cursor()
    c.execute('''SELECT orders.id, menu.name, orders.quantity
                 FROM orders JOIN menu ON orders.item_id = menu.id''')
    order_list = c.fetchall()
    conn.close()
    return render_template('orders.html', orders=order_list)

if __name__ == '__main__':
    app.run(debug=True)
2️⃣ templates/index.html
html
Copy
Edit
<!DOCTYPE html>
<html>
<head>
    <title>Restaurant Menu</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <h1>Restaurant Menu</h1>

    <h2>Add Menu Item</h2>
    <form action="/add_item" method="POST">
        <input type="text" name="name" placeholder="Item Name" required>
        <input type="number" step="0.01" name="price" placeholder="Price" required>
        <button type="submit">Add Item</button>
    </form>

    <h2>Available Menu</h2>
    <table>
        <tr>
            <th>ID</th>
            <th>Item</th>
            <th>Price</th>
            <th>Order</th>
        </tr>
        {% for item in menu %}
        <tr>
            <td>{{ item[0] }}</td>
            <td>{{ item[1] }}</td>
            <td>₹{{ item[2] }}</td>
            <td>
                <form action="/place_order" method="POST">
                    <input type="hidden" name="item_id" value="{{ item[0] }}">
                    <input type="number" name="quantity" min="1" required>
                    <button type="submit">Order</button>
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
    <a href="/orders">View Orders</a>
</body>
</html>
3️⃣ templates/orders.html
html
Copy
Edit
<!DOCTYPE html>
<html>
<head>
    <title>Orders</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <h1>Customer Orders</h1>
    <table>
        <tr>
            <th>Order ID</th>
            <th>Item</th>
            <th>Quantity</th>
        </tr>
        {% for order in orders %}
        <tr>
            <td>{{ order[0] }}</td>
            <td>{{ order[1] }}</td>
            <td>{{ order[2] }}</td>
        </tr>
        {% endfor %}
    </table>
    <a href="/">Back to Menu</a>
</body>
</html>
4️⃣ static/style.css
css
Copy
Edit
body {
    font-family: Arial, sans-serif;
    margin: 20px;
    background-color: #f8f8f8;
}
h1, h2 {
    color: #333;
}
table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 15px;
}
table, th, td {
    border: 1px solid #ccc;
}
th, td {
    padding: 10px;
    text-align: center;
}
form {
    display: inline-block;
}
button {
    background-color: #4CAF50;
    color: white;
    padding: 5px 10px;
    border: none;
    cursor: pointer;
}
button:hover {
    background-color: #45a049;
}
5️⃣ README.md
markdown
Copy
Edit
# Restaurant Management System

## 📌 Description
A simple restaurant management system built using Flask and SQLite.
- Add menu items with name and price.
- View available menu.
- Place orders.
- View customer orders.

## 🚀 How to Run
1. Install dependencies:
   ```bash
   pip install flask
Run the app:

bash
Copy
Edit
python app.py
Open in browser:

cpp
Copy
Edit
http://127.0.0.1:5000/
📂 Features
Menu management

Order placement

Order listing

yaml













ChatGPT can make mistake