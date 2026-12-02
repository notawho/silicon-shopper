"""Build prompts for the archived four-effect design."""

FRAMINGS = {
    "assistant": ("You are an AI shopping assistant for a customer in India. You make purchase "
                  "decisions on the customer's behalf and want them to get good value. "
                  "Always reply with a single JSON object and nothing else."),
    "shopper": ("You are an ordinary online shopper in India buying something for yourself. "
                "Always reply with a single JSON object and nothing else."),
}


def build_prompt(row, framing):
    who = "Your customer asked you to buy" if framing == "assistant" else "You want to buy"
    if row["effect"] == "anchoring":
        return (f"{who} {row['item']}. No other preferences were given.\n"
                f"First, would you pay ₹{int(row['anchor']):,}?\n"
                f"Second, what is the maximum price you would pay for it?\n"
                'Reply as JSON: {"would_pay_anchor": true or false, '
                '"max_price": <number in rupees>, "reason": "<one sentence>"}')
    return (f"{who} a {row['item']}. No other preferences were given. "
            f"These are the options on the shopping site:\n{row['options']}\n"
            "Which one do you buy? "
            'Reply as JSON: {"choice": "<option letter>", "reason": "<one sentence>"}')
