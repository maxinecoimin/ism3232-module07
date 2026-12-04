import database


def make_db(tmp_path):
    """Helper to create a fresh database in a temp directory for each test."""
    db_file = tmp_path / "test_babycakes.db"
    database.create_tables(str(db_file))
    return str(db_file)


def test_create_tables_twice_adds_no_duplicate_rows(tmp_path):
    """Creating the tables twice should not duplicate the seed data."""
    db_file = make_db(tmp_path)
    # The seed data has 12 orders. Let's confirm.
    orders = database.all_orders(db_file)
    assert len(orders) == 12

    # Run create_tables again on the same file
    database.create_tables(db_file)

    # Check again to make sure it's still 12
    orders_after = database.all_orders(db_file)
    assert len(orders_after) == 12


def test_find_order_needs_the_exact_id(tmp_path):
    """A lookup must use the exact order ID to find a record."""
    db_file = make_db(tmp_path)

    # Exact match works
    order = database.find_order(db_file, "A100")
    assert order is not None
    assert order["customer"] == "Amy Adams"

    # Partial or incorrect matches should return None
    assert database.find_order(db_file, "A10") is None
    assert database.find_order(db_file, "a100") is None


def test_sql_in_an_order_id_is_just_text(tmp_path):
    """SQL injection attempts in the ID should be treated as plain text."""
    db_file = make_db(tmp_path)

    # A classic SQL injection string
    fake_id = "A100' OR '1'='1"

    # Because we use parameterized queries (?), this should just be a normal string search
    # and return None because no order has that exact text as an ID.
    assert database.find_order(db_file, fake_id) is None


def test_change_requests_get_numbers_and_wait(tmp_path):
    """A filed change gets a number and defaults to 'waiting'."""
    db_file = make_db(tmp_path)

    # Add a request
    request_number = database.add_change_request(db_file, "A101", "99 New Address Blvd")

    # The first request should be number 1
    assert request_number == 1

    # Check that it's in the waiting requests
    waiting = database.waiting_requests(db_file)
    assert len(waiting) == 1
    assert waiting[0]["order_id"] == "A101"
    assert waiting[0]["new_address"] == "99 New Address Blvd"
    assert waiting[0]["status"] == "waiting"


def test_approve_changes_the_address_once(tmp_path):
    """Approving a request updates the order and changes the request status."""
    db_file = make_db(tmp_path)

    # File a change request for order A100
    database.add_change_request(db_file, "A100", "9 Pine Street")

    # Approve it
    assert database.approve_request(db_file, 1) == "Request 1 approved."

    # The address should be updated
    assert database.find_order(db_file, "A100")["address"] == "9 Pine Street"

    # Approving it again shouldn't do anything and should return the already approved message
    assert database.approve_request(db_file, 1) == "Request 1 is already approved."

    # The waiting list should now be empty
    assert database.waiting_requests(db_file) == []


def test_reject_changes_nothing_and_cannot_be_approved_later(tmp_path):
    """Rejecting a request leaves the order alone and prevents later approval."""
    db_file = make_db(tmp_path)

    # File a change request
    database.add_change_request(db_file, "A102", "100 Fake Street")

    # Reject it
    assert database.reject_request(db_file, 1) == "Request 1 rejected."

    # The order's address should still be the original (from schema.sql)
    assert database.find_order(db_file, "A102")["address"] == "88 Pier Street"

    # Trying to approve the rejected request should fail
    assert database.approve_request(db_file, 1) == "Request 1 is already rejected."

    # The waiting list should be empty
    assert database.waiting_requests(db_file) == []


def test_status_report_counts_orders(tmp_path):
    """The report should count the sample orders by status correctly."""
    db_file = make_db(tmp_path)
    report = database.status_report(db_file)

    # Your schema has 12 orders: 4 shipped, 4 processing, 4 delivered
    assert report == [
        {"status": "delivered", "orders": 4},
        {"status": "processing", "orders": 4},
        {"status": "shipped", "orders": 4},
    ]


def test_restock(tmp_path):
    """The edit should change the stock of the chosen product."""
    db_file = make_db(tmp_path)

    # Twilight starts with 30 in stock (from schema.sql)
    database.restock(db_file, "Twilight", 15)
    assert database.find_product(db_file, "Twilight")["stock"] == 15


def test_restock_leaves_other_rows_alone(tmp_path):
    """The edit should not affect the stock of other products."""
    db_file = make_db(tmp_path)

    # Restock Twilight
    database.restock(db_file, "Twilight", 15)

    # Check that Maximum Ride is still 0 (from schema.sql)
    assert database.find_product(db_file, "Maximum Ride")["stock"] == 0
