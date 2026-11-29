import database
from agent import SupportChatbot
from fake_model import FakeModel
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from tools import BabyCakesTools


class SilentModel:
    """A model that never has an answer. It stands in for Ollama being switched off."""

    def decide(self, instructions, history, tools):
        return None


def make_bot(tmp_path, model):
    """Build a chatbot over a fresh database with the sample rows."""
    db_file = tmp_path / "test.db"
    database.create_tables(str(db_file))
    return SupportChatbot("Coco", "Be friendly.", BabyCakesTools(str(db_file)), model)


def ask_for_tool(name, arguments):
    """Build the decision a model returns when it wants a tool."""
    return {"tool": name, "arguments": arguments}


def test_agent_falls_back_when_model_fails(tmp_path):
    """The agent should use the second model if the first has no answer."""
    silent = SilentModel()
    keyword = KeywordModel()
    fallback_model = FallbackModel(silent, keyword)
    bot = make_bot(tmp_path, fallback_model)
    reply = bot.respond("Hello")
    assert "Hello!" in reply


def test_model_chosen_lookup_answers_from_the_database(tmp_path):
    """The agent should look up the order and pass the result back to the model."""
    model = FakeModel(
        [
            ask_for_tool("look_up_order", {"order_id": "A101"}),
            {"text": "Your order A101 is still processing."},
        ]
    )
    bot = make_bot(tmp_path, model)
    bot.respond("Has my order A101 shipped?")
    assert "processing" in bot.history[1]["content"].lower()


def test_made_up_address_never_reaches_the_database(tmp_path):
    """If the customer didn't type an address, the change request should be refused."""
    model = FakeModel(
        [
            ask_for_tool(
                "request_address_change",
                {"order_id": "A102", "new_address": "123 Main St"},
            ),
            {"text": "What is the new address?"},
        ]
    )
    bot = make_bot(tmp_path, model)
    bot.respond("Please change the address on order A102")
    assert database.waiting_requests(bot.tools.db_file) == []
