from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Order save API
@app.route('/place-order', methods=['POST'])
def place_order():
    data = request.get_json()

    item = data['item']
    price = data['price']
    qty = data['quantity']
    total = data['total']

    conn = sqlite3.connect('orders.db')
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO orders (item, price, quantity, total)
        VALUES (?, ?, ?, ?)
    """, (item, price, qty, total))

    conn.commit()
    conn.close()

    return jsonify({"message": "Order saved"}), 200


# Dashboard route
@app.route('/orders')
def show_orders():
    conn = sqlite3.connect('orders.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders")
    rows = cursor.fetchall()
    conn.close()

    return jsonify(rows)


if __name__ == '__main__':
    app.run(debug=True)
