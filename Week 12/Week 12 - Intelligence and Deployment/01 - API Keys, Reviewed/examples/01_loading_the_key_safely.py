"""
LOADING THE KEY SAFELY
==========================
Week 9's lesson, one more time, for the one secret this whole week revolves
around.
Run:  python 01_loading_the_key_safely.py
"""

import os

# --- 1. Never this - not even "just for testing" -----------------------

# BAD:
# api_key = "sk-abc123realsecretvalue"


# --- 2. This - every time, from the start --------------------------

api_key = os.environ.get("AI_API_KEY")

if api_key is None:
    print("No API key set - the AI feature will be skipped, not crash.")
else:
    print("Key loaded (never printed here, on purpose).")


# --- 3. A function that fails clearly, when the feature genuinely needs
# the key to work at all - different from "quietly skip" (Topic 2 shows
# both patterns, used in different places)

def require_key():
    """Return the API key, or raise a clear error if it is missing."""
    key = os.environ.get("AI_API_KEY")
    if key is None:
        raise RuntimeError(
            "AI_API_KEY is not set. Set it before running this feature."
        )
    return key

try:
    require_key()
except RuntimeError as e:
    print("Caught it cleanly:", e)


# --- 4. In Streamlit, the same idea uses st.secrets instead -----------
# api_key = st.secrets.get("AI_API_KEY")   # Week 11's version of this


# --- 5. Same idea, three fields ---------------------------------------------
# Same "quietly skip" pattern - the core feature still works without the key.

if api_key is None:
    print("AI summary: skipped (Security Dashboard still works.)")   # AI / Data Science
    print("AI data analysis: skipped (Security Data still available)")            # Cyber Security
    print("AI recommendations: skipped (Manage Security Records still works)")    # IT


# --- TRY IT ------------------------------------------------------------------
# 1. Set AI_API_KEY in your terminal and confirm os.environ.get() finds it.
# 2. Unset it and confirm require_key() raises a clear error instead of a
#    confusing one from deep inside a library.
# 3. Explain, in one sentence, when you would want "quietly skip the
#    feature" instead of "raise a clear error".
#I will quietly skip an optional feature when the main application is running since it works without needing it, such as the Security Dashboard working fine without needing an AI summary.