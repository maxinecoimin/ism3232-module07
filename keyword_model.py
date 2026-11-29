# keyword_model.py
# Author: Maxine Coimin

import re


class KeywordModel:
    """A stand-in model that decides with keyword rules. It needs no AI."""

    def decide(self, instructions, history, tools):
        """Return a reply or a tool request, based on the last message."""
        last = history[-1]

        # If the last message was a tool response, just return the text
        if last["role"] == "tool":
            return {"text": last["content"]}

        text = last["content"].lower()

        # 1. Look up an order
        if "order" in text and ("where" in text or "status" in text):
            # Extract the order ID (e.g., A100) from the text using regex
            match = re.search(r"\b(a\d{3})\b", text)
            order_id = match.group(1).upper() if match else ""

            return {"tool": "look_up_order", "arguments": {"order_id": order_id}}

        # 2. Change an address/order
        if "change" in text or "address" in text:
            match = re.search(r"\b(a\d{3})\b", text)
            order_id = match.group(1).upper() if match else ""

            return {
                "tool": "file_change_request",
                "arguments": {
                    "order_id": order_id,
                    "new_address": last[
                        "content"
                    ],  # Passing the whole sentence as the new address for now
                },
            }

        # 3. Greetings
        if "hello" in text or "hi" in text:
            return {
                "text": "Hello! I can help you check an order status or file a change request."
            }

        return {
            "text": "I'm not sure how to help with that. I can check an order or file a change request."
        }
