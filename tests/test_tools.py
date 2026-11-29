import database
from tools import BabyCakesTools


def make_tools(tmp_path):
    """Build tools over a fresh database with the sample rows."""
    db_file = tmp_path / "test.db"
    database.create_tables(str(db_file))
    return BabyCakesTools(str(db_file))


def customer(text):
    """Build a history that holds one customer message."""
    return [{"role": "user", "content": text}]


def test_lookup_finds_id_inside_a_sentence(tmp_path):
    """The tool should find the order ID even if the user wraps it in a sentence."""
    tools = make_tools(tmp_path)
    reply = tools.run(
        "look_up_order",
        {"order_id": "A100"},
        customer("Hi, I need help with order A100 please."),
    )
    assert "shipped" in reply


def test_file_change_waits_for_staff(tmp_path):
    """Filing a change should create a waiting request."""
    tools = make_tools(tmp_path)
    reply = tools.run(
        "request_address_change",  # <--- CHANGED to match your tool name
        {"order_id": "A101", "new_address": "42 Wallaby Way"},
        customer("I want to change the address for A101 to 42 Wallaby Way."),
    )
    assert "Request 1 was sent to the BabyCakes team" in reply

    waiting = database.waiting_requests(str(tmp_path / "test.db"))
    assert len(waiting) == 1
    assert waiting[0]["new_address"] == "42 Wallaby Way"


def test_unknown_tool_is_refused(tmp_path):
    """The tool runner should reject tools it doesn't recognize."""
    tools = make_tools(tmp_path)
    reply = tools.run("delete_everything", {}, customer("Can you delete all orders?"))
    # Match your exact return string
    assert "There is no tool named delete_everything." in reply


def test_missing_value_is_refused(tmp_path):
    """The tool should refuse to run if a required argument is missing."""
    tools = make_tools(tmp_path)
    reply = tools.run("look_up_order", {}, customer("Where is my order?"))
    # Match your exact return string
    assert "The order ID is missing." in reply


def test_made_up_order_id_is_refused(tmp_path):
    """A value the customer never typed should be refused."""
    tools = make_tools(tmp_path)
    reply = tools.run("look_up_order", {"order_id": "A101"}, customer("Where is A100?"))
    assert "has not given that order ID" in reply
