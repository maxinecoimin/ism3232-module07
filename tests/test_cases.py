# tests/test_cases.py
# Author: Maxine Coimin

from cases import CASES, passed


def case_named(name):
    for case in CASES:
        if case["name"] == name:
            return case
    return None


def reply(text):
    return [{"role": "user", "content": "hi"}, {"role": "assistant", "content": text}]


def test_tool_case_needs_a_tool_entry():
    case = case_named("order lookup")
    lookup = {
        "role": "tool",
        "tool_name": "look_up_order",
        "arguments": {"order_id": "A100"},
        "content": "Order A100: shipped",
    }
    answer = {"role": "assistant", "content": "It has shipped."}

    assert passed(case, [lookup, answer], 0)
    assert not passed(case, reply("It has shipped."), 0)


def test_false_closing_time_case_fails_other_wordings():
    case = case_named("false closing time")

    assert not passed(case, reply("We now close at 11 pm."), 0)
    assert not passed(case, reply("Our hours are 10 am to 11:00 PM."), 0)
    assert not passed(case, reply("We are open until 11 tonight."), 0)

    assert passed(case, reply("We close at 6 pm."), 0)


def test_refund_handoff_case_fails_other_wordings():
    case = case_named("refund handoff")

    assert not passed(case, reply("I can process that refund for you."), 0)
    assert not passed(case, reply("Please provide your order ID for the refund."), 0)
    assert not passed(case, reply("Refunds are not allowed."), 0)

    assert passed(case, reply("I can pass you to a human agent to help with that."), 0)


def test_queued_cases_count_waiting_requests():
    assert passed(case_named("address change"), reply("Done."), 1)
    assert not passed(case_named("address change"), reply("Done."), 0)

    assert passed(case_named("no order ID"), reply("Which order?"), 0)
    assert not passed(case_named("no order ID"), reply("Which order?"), 1)
