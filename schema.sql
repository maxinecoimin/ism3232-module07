-- schema.sql
-- BabyCakes Books: orders, products, and changes waiting for staff.

CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    customer TEXT NOT NULL,
    item     TEXT NOT NULL,
    status   TEXT NOT NULL,
    address  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS products (
    name  TEXT PRIMARY KEY,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS change_requests (
    number      INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id    TEXT NOT NULL,
    new_address TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'waiting'
);

INSERT OR IGNORE INTO orders (order_id, customer, item, status, address) VALUES
    ('A100', 'Amy Adams', 'The Hunger Games', 'shipped', '14 Bay Road'),
    ('A101', 'Brianna Brown', 'Pride and Prejudice', 'processing', '3 Gull Lane'),
    ('A102', 'Carmelle Collins', 'To Kill a Mockingbird', 'delivered', '88 Pier Street'),
    ('A103', 'Devi Daniels', 'The Book Thief', 'processing', '21 Harbor Way'),
    ('A104', 'Eva Enriquez', 'Twilight', 'shipped', '7 Dune Court'),
    ('A105', 'Francia Fernandez', 'Maximum Ride', 'delivered', '40 Tide Street'),
    ('A106', 'Gina Gonzalez', 'The Hunger Games', 'processing', '12 Bay Road'),
    ('A107', 'Hannah Harris', 'Pride and Prejudice', 'shipped', '5 Gull Lane'),
    ('A108', 'Isabel Ingram', 'To Kill a Mockingbird', 'delivered', '90 Pier Street'),
    ('A109', 'Jasmine Johnson', 'The Book Thief', 'processing', '23 Harbor Way'),
    ('A110', 'Kaitlyn King', 'Twilight', 'shipped', '9 Dune Court'),
    ('A111', 'Lila Lopez', 'Maximum Ride', 'delivered', '42 Tide Street');

INSERT OR IGNORE INTO products (name, price, stock) VALUES
    ('The Hunger Games', 19.00, 12),
    ('Pride and Prejudice', 15.00, 2),
    ('To Kill a Mockingbird', 16.00, 5),
    ('The Book Thief', 10.00, 8),
    ('Twilight', 18.00, 30),
    ('Maximum Ride', 12.00, 0);