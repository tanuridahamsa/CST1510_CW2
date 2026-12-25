"""
MAKING A FEATURE OPTIONAL
============================
The shape this week's AI feature actually takes: everything else works
whether or not the key is set.
Run:  python 02_making_a_feature_optional.py
"""

import os

def get_ai_summary(text):
    """Return a fake 'summary', or None if no key is set - never crashes."""
    api_key = os.environ.get("AI_API_KEY")
    if api_key is None:
        return None
    # a real call would go here - Topic 2 shows it
    return f"(summary of: {text[:20]}...)"


def render_report(records):
    """The REQUIRED part of the app - runs completely, with or without AI."""
    print(f"Checked {len(records)} repository security records.")
    for r in records:
        print(" -", r)

    summary = get_ai_summary(str(records))
    if summary:
        print("AI repository summary:", summary)
    else:
        print("(AI repository summary skipped - no API key set)")


# --- Demonstrating both paths without needing a real key here --------

render_report(["Repository 1: 20 open issues", "Repository 2: 150 open issues"])


# --- The pattern, stated plainly -----------------------------------------
# 1. The REQUIRED feature (render_report) never depends on the optional one.
# 2. The optional function returns None instead of raising, when its
#    precondition (a key) is not met.
# 3. The caller checks for None and degrades gracefully - a message, not a
#    crash, not a missing section with no explanation.


# --- TRY IT ------------------------------------------------------------------
# 1. Set AI_API_KEY to any placeholder value and re-run this - confirm
#    the "AI summary" line changes.
# 2. Write your own optional_feature(data) that returns None without a key,
#    following the same shape.
# 3. Explain, in one sentence, why render_report() calling get_ai_summary()
#    is fine, but get_ai_summary() should never be required for
#    render_report() to finish.

def optional_feature(data):
    api_key = os.environ.get("AI_API_KEY")

    if api_key is None:
        return None

    return f"AI recommendation: Review {data}."

recommendation = optional_feature("Repository 2 with 150 open issues")

if recommendation:
    print(recommendation)

else:
    print("AI recommendation skipped - no API key set.")

#The render_report() function will call get_ai_summary() to give additional information, but it will still display the repository records without needing an AI summary.