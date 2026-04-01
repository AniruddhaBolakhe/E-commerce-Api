from database import connection, cursor

# ================= AUTH =================
def get_user_by_email(email):
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    return cursor.fetchone()

def get_user_by_username(username):
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    return cursor.fetchone()

def create_user(username, email, password):
    cursor.execute(
        "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
        (username, email, password)
    )
    connection.commit()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    return cursor.fetchone()

def get_user_by_credentials(email, password):
    cursor.execute(
        "SELECT * FROM users WHERE email = ? AND password = ?",
        (email, password)
    )
    return cursor.fetchone()


# ================= CATEGORY =================
def create_category(name):
    cursor.execute("INSERT INTO categories (name) VALUES (?)", (name,))
    connection.commit()

def get_categories():
    cursor.execute("SELECT * FROM categories")
    return cursor.fetchall()


# ================= PRODUCT =================
def create_product(name, description, price, stock, category_id):
    cursor.execute(
        "INSERT INTO products (name, description, price, stock, category_id) VALUES (?, ?, ?, ?, ?)",
        (name, description, price, stock, category_id)
    )
    connection.commit()

def get_products():
    cursor.execute("SELECT * FROM products")
    return cursor.fetchall()

def get_product(product_id):
    cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    return cursor.fetchone()

def update_product(product_id, name, description, price, stock, category_id):
    cursor.execute(
        "UPDATE products SET name=?, description=?, price=?, stock=?, category_id=? WHERE id=?",
        (name, description, price, stock, category_id, product_id)
    )
    connection.commit()

def delete_product(product_id):
    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
    connection.commit()


# ================= CART =================
def get_or_create_cart(user_id):
    cursor.execute("SELECT * FROM carts WHERE user_id = ?", (user_id,))
    cart = cursor.fetchone()

    if not cart:
        cursor.execute("INSERT INTO carts (user_id) VALUES (?)", (user_id,))
        connection.commit()
        cursor.execute("SELECT * FROM carts WHERE user_id = ?", (user_id,))
        cart = cursor.fetchone()

    return cart

def add_to_cart(user_id, product_id, quantity):
    cart = get_or_create_cart(user_id)
    cursor.execute(
        "INSERT INTO cart_items (cart_id, product_id, quantity) VALUES (?, ?, ?)",
        (cart[0], product_id, quantity)
    )
    connection.commit()

def get_cart_items(user_id):
    cart = get_or_create_cart(user_id)
    cursor.execute("SELECT * FROM cart_items WHERE cart_id = ?", (cart[0],))
    return cursor.fetchall()

def remove_from_cart(item_id):
    cursor.execute("DELETE FROM cart_items WHERE id = ?", (item_id,))
    connection.commit()


# ================= ORDER =================
def create_order(user_id, total):
    cursor.execute(
        "INSERT INTO orders (user_id, total) VALUES (?, ?)",
        (user_id, total)
    )
    connection.commit()
    return cursor.lastrowid

def add_order_item(order_id, product_id, quantity, price):
    cursor.execute(
        "INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
        (order_id, product_id, quantity, price)
    )
    connection.commit()

def clear_cart(cart_id):
    cursor.execute("DELETE FROM cart_items WHERE cart_id = ?", (cart_id,))
    connection.commit()