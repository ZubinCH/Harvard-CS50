import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""
    username = db.execute("SELECT username FROM users WHERE id = ?", session["user_id"])[0]["username"]
    user_id = session["user_id"]
    user_balance = db.execute("SELECT cash FROM users WHERE id = ?", user_id)[0]["cash"]

    portfolio = db.execute("""
        SELECT symbol, SUM(shares) AS net_shares
        FROM (
            SELECT symbol, shares FROM purchases WHERE user_id = ?
            UNION ALL
            SELECT symbol, -shares FROM unloads WHERE user_id = ?
        ) AS combined_trades
        GROUP BY symbol
    """,
    user_id, user_id
    )

    total_value = 0

    for stocks in portfolio:
        stock = lookup(stocks["symbol"])
        if stock is None:
            continue

        stocks["total_value"] = stock["price"] * stocks["net_shares"]
        stocks["name"] = stock["name"]
        stocks["price"] = stock["price"]
        total_value += stocks["total_value"]


    return render_template("index.html", 
        username=username, 
        user_balance=user_balance, 
        portfolio=portfolio, 
        total_value=total_value,
        usd=usd
    )


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    if request.method == "GET":
        symbol = request.args.get("stock_symbol", "").strip()

        if not symbol:
            return render_template("buy.html")

        stock = lookup(symbol)

        if stock is None:
            return apology("Invalid stock symbol")

        return render_template(
            "buy.html",
            stock_symbol=stock["symbol"],
            stock_name=stock["name"],
            stock_price=stock["price"],
            usd=usd
        )

    symbol = request.form.get("symbol_of_stock", "").strip()
    if not symbol:
        return apology("Invalid symbol")

    stock = lookup(symbol)
    if stock is None:
        return apology("Invalid stock symbol")

    quantity = request.form.get("quantity")
    if not quantity:
        return apology("Invalid quantity of stock")

    try:
        quantity = int(quantity)
    except ValueError:
        return apology("Invalid number of shares")
    if quantity < 1:
        return apology("Invalid number of shares")

    total_cost = round(stock["price"] * quantity, 2)
    curr_balance = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])[0]["cash"]
    if total_cost > curr_balance:
        return apology("Insufficient funds")

    new_balance = round(curr_balance - total_cost, 2)

    db.execute("INSERT INTO purchases (user_id, symbol, shares, price) VALUES (?, ?, ?, ?)", 
               session["user_id"], 
               stock["symbol"],
               quantity,
               stock["price"]
    )

    db.execute("UPDATE users SET cash = ? WHERE id = ?", new_balance, session["user_id"])
    
    

    return redirect("/")


@app.route("/history", methods=["GET"])
@login_required
def history():
    """Show history of transactions"""
    transactions = db.execute("""
    SELECT symbol, shares, price, transacted 
    FROM (
        SELECT symbol, shares, price, transacted FROM purchases WHERE user_id = ?
        UNION ALL
        SELECT symbol, -shares, price, transacted FROM unloads WHERE user_id = ?
    ) AS combined_trades
    ORDER BY transacted DESC
    """,
    session["user_id"], session["user_id"])

    for transaction in transactions:
        if transaction["shares"] < 0:
            transaction["type"] = "Sold"
        else:
            transaction["type"] = "Bought"


    return render_template("history.html", transactions=transactions)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""
    if request.method == "GET":
        return render_template("quote.html")

    try:
        symbol = request.form.get("symbol", "").strip()
        if not symbol:
            return apology("Enter symbol")
        
        stock = lookup(symbol)
        if stock is None:
            return render_template("quoted.html")
        
        return render_template("quoted.html", stock_symbol=stock["symbol"], stock_name=stock["name"], price=stock["price"], usd=usd)
    except (ValueError, KeyError):
        return apology("Invalid search")



@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    session.clear()

    if request.method == "GET":
        return render_template("register.html")

    
    username = request.form.get("username")
    password = request.form.get("password")
    confirmation = request.form.get("confirmation")

    if not username:
        return apology("Invalid username")
    username = username.strip()

    if not password or not confirmation:
        return apology("Invalid password")

    if password != confirmation:
        return apology("Passwords do not match")

    existing = db.execute("SELECT id FROM users WHERE username = ?", username)
    if existing:
        return apology("Username already exists")

    password_hash = generate_password_hash(password)
    db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", username, password_hash)


    return redirect("/login")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    if request.method == "GET":
        symbol = request.args.get("symbol", "").strip()
        if not symbol:
            return render_template("sell.html")
        stock = lookup(symbol)
        if stock is None:
            return render_template("sell.html")

        return render_template("sell.html", stock=stock)

    symbol = request.form.get("symbol", "").strip()
    shares = request.form.get("shares")

    if not symbol or not shares:
        return apology("Please fill all details in form")

    try:
        shares = int(shares)
    except ValueError:
        return apology("Invalid shares")
    if shares < 1:
        return apology("Invalid shares")

    result = db.execute("""
            SELECT COALESCE(SUM(shares), 0) AS net_shares
            FROM (
                SELECT shares FROM purchases WHERE user_id = ? AND symbol = ?
                UNION ALL
                SELECT -shares FROM unloads WHERE user_id = ? AND symbol = ?
            ) AS combined_trades
        """,
        session["user_id"], symbol, session["user_id"], symbol
        )

    shares_held = result[0]["net_shares"]

    if shares > shares_held:
        return apology("You don't own this many shares")

    stock = lookup(symbol)
    if stock is None:
        return apology("Invalid symbol")

    total_value = stock["price"] * shares

    balance = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])[0]["cash"]

    balance += total_value
    db.execute("UPDATE users SET cash = ? WHERE id = ?", balance, session["user_id"])
    db.execute("INSERT INTO unloads (user_id, symbol, shares, price) VALUES (?, ?, ?, ?)",
        session["user_id"],
        stock["symbol"], 
        shares, 
        stock["price"]
    )

    return redirect("/")
