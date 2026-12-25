"""
TESTING WITHOUT THE REAL NETWORK
====================================
You cannot (and should not) hit a real API in every test run - slow,
sometimes down, and costs money if it's a paid one. Mocking replaces the
real call with a fake one that behaves the same way, for the test.
Run:  pytest 02_testing_without_the_real_network.py
"""

from unittest.mock import MagicMock

# --- 1. The function under test - it calls something external -----------

def ask(client, messages, user_text):
    """Append the user's message, call the API, append and return the reply."""
    messages.append({"role": "user", "content": user_text})
    response = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    return reply


# --- 2. A mock stands in for the real OpenAI client -----------------
# You decide exactly what it "returns" - no network, no key, no cost.

def make_fake_client(fake_reply):
    client = MagicMock()
    client.chat.completions.create.return_value.choices = [
        MagicMock(message=MagicMock(content=fake_reply))
    ]
    return client


# --- 3. Testing the LOGIC, not OpenAI's servers ---------------------
# This test would pass or fail the same way whether or not the real API
# even exists right now - that is exactly the point.

def test_ask_appends_user_and_assistant_messages():
    client = make_fake_client("4")
    messages = [{"role": "system", "content": "test"}]

    reply = ask(client, messages, "what is 2+2?")

    assert reply == "4"
    assert messages[-2] == {"role": "user", "content": "what is 2+2?"}
    assert messages[-1] == {"role": "assistant", "content": "4"}


def test_ask_returns_the_mocked_reply():
    client = make_fake_client("Monitoring open issues helps them to identify potential security risks.")
    reply = ask(client, [{"role": "system", "content": "test"}], "Why is monitoring open issues important?")
    assert reply == "Monitoring open issues helps them to identify potential security risks."


def test_ask_adds_two_messages():
    client = make_fake_client("Review the repository security risks.")
    messages = [{"role": "system", "content": "test"}]

    before = len(messages)

    ask(client, messages, "How can repository security be improved?")

    assert len(messages) == before + 2

if __name__ == "__main__":
    test_ask_appends_user_and_assistant_messages()
    test_ask_returns_the_mocked_reply()
    test_ask_adds_two_messages()
    print("all three tests passed, with no real API call made")


# --- TRY IT ------------------------------------------------------------------
# 1. Change make_fake_client's reply and confirm the test still passes -
#    it is testing the LOGIC, not a specific answer.
# 2. Write a test that confirms ask() adds exactly 2 new items to messages,
#    regardless of what the reply text is.
# 3. Explain, in one sentence, why testing bcrypt-based login (Week 9) does
#    not need a mock, but testing this does.
#Testing bcrypt-based login will not need a mock since it runs locally without needing a network connection, while testing an API call will need a mock to avoid depending on an external service.
