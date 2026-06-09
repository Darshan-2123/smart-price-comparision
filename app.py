from flask import Flask, render_template, request, redirect, session
import sqlite3
import random

app = Flask(__name__)
app.secret_key = "smartprice123"

products = [
    {
        "id": 1,
        "name": "iPhone 16",
        "current_price": 77999,
        "previous_price": 82999,
        "offer": "10% Bank Discount",
        "website": "Flipkart",
        "url": "https://www.flipkart.com"
    },
    {
        "id": 2,
        "name": "Samsung S25",
        "current_price": 68999,
        "previous_price": 72999,
        "offer": "No Cost EMI",
        "website": "Amazon",
        "url": "https://www.amazon.in"
    },
    {
        "id": 3,
        "name": "OnePlus 13",
        "current_price": 52999,
        "previous_price": 56999,
        "offer": "₹3000 Cashback",
        "website": "Flipkart",
        "url": "https://www.flipkart.com"
    },
    {
        "id": 4,
        "name": "Redmi Note 15",
        "current_price": 21999,
        "previous_price": 24999,
        "offer": "5% Instant Discount",
        "website": "Amazon",
        "url": "https://www.amazon.in"
    },
    {
        "id": 5,
        "name": "Dell Inspiron",
        "current_price": 54999,
        "previous_price": 59999,
        "offer": "Laptop Exchange Bonus",
        "website": "Amazon",
        "url": "https://www.amazon.in"
    },
    {
        "id": 6,
        "name": "HP Victus",
        "current_price": 63999,
        "previous_price": 69999,
        "offer": "Gaming Offer",
        "website": "Flipkart",
        "url": "https://www.flipkart.com"
    },
    {
        "id": 7,
        "name": "AirPods Pro",
        "current_price": 21999,
        "previous_price": 24999,
        "offer": "Free Delivery",
        "website": "Amazon",
        "url": "https://www.amazon.in"
    },
    {
        "id": 8,
        "name": "Sony WH1000XM5",
        "current_price": 27999,
        "previous_price": 32999,
        "offer": "₹5000 Off",
        "website": "Amazon",
        "url": "https://www.amazon.in"
    },
    {
        "id": 9,
        "name": "iPad Air",
        "current_price": 54999,
        "previous_price": 59999,
        "offer": "Student Offer",
        "website": "Flipkart",
        "url": "https://www.flipkart.com"
    },
    {
        "id": 10,
        "name": "MacBook Air",
        "current_price": 89999,
        "previous_price": 99999,
        "offer": "₹10000 Discount",
        "website": "Amazon",
        "url": "https://www.amazon.in"
    }
]


def init_db():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT,
    address TEXT
    )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    search = request.args.get("search", "")

    if search:
        filtered = [
            p for p in products
            if search.lower() in p["name"].lower()
        ]
    else:
        filtered = products

    return render_template("index.html", products=filtered)


@app.route("/product/<int:id>")
def product(id):
    product = next(
        (p for p in products if p["id"] == id),
        None
    )
    return render_template(
        "product.html",
        product=product
    )


@app.route("/details/<int:id>")
def details(id):
    product = next(
        (p for p in products if p["id"] == id),
        None
    )
    return render_template(
        "details.html",
        product=product
    )


@app.route("/otp/<int:id>", methods=["POST"])
def otp(id):

    session["otp"] = "1234"

    session["name"] = request.form["name"]
    session["email"] = request.form["email"]
    session["phone"] = request.form["phone"]
    session["address"] = request.form["address"]

    product = next(
        (p for p in products if p["id"] == id),
        None
    )

    return render_template(
        "otp.html",
        product=product
    )
    

    return render_template(
        "otp.html",
        product=product,
        otp=otp
    )


@app.route("/verify/<int:id>", methods=["POST"])
def verify(id):

    entered = request.form["otp"]

    if entered == session["otp"]:

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO users
            (name,email,phone,address)
            VALUES(?,?,?,?)
            """,
            (
                session["name"],
                session["email"],
                session["phone"],
                session["address"]
            )
        )

        conn.commit()
        conn.close()

        product = next(
            (p for p in products if p["id"] == id),
            None
        )

        return redirect(product["url"])

    return "Wrong OTP"


@app.route("/admin")
def admin():

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")

    users = cur.fetchall()

    conn.close()

    return render_template(
        "admin.html",
        users=users
    )


if __name__ == "__main__":
    init_db()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )