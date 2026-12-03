"""spam_rules.py · Your spam filter rules.
Assignment 3: Build a Spam Filter With Rules
MCCTC | 145130 Applications of AI
"""

def is_spam(message):
    """Return True if the message is spam. Return False if it is not."""
    text = message.lower()

    # =========================================================================
    # PART 2 (STEP 8) FIXES: Exceptions / Whitelist Rules
    # Rules that say "not spam" (return False) run FIRST so normal messages
    # that happen to contain words like "free" or "congratulations" aren't blocked.
    # =========================================================================
    if "free throw" in text:
        return False
    if "making varsity" in text:
        return False
    if "prayer request" in text:
        return False
    if "free to help" in text:
        return False
    if "call me back" in text:
        return False

    # =========================================================================
    # PART 1 (STEP 3 & 4): Spam Rules
    # ----- STEP 3: write your first rule below this line -----
    # =========================================================================
    if "winner" in text:
        return True

    # Rule 2: Claim prize / cash
    if "claim" in text:
        return True

    # Rule 3: Prize offers
    if "prize" in text:
        return True

    # Rule 4: Fake urgency
    if "urgent" in text:
        return True

    # Rule 5: Call now scams
    if "call now" in text:
        return True

    # Rule 6: Phishing links & free cash
    if "click here" in text:
        return True
    if "free cash" in text:
        return True
    if "congratulations" in text:
        return True

    # =========================================================================
    # PART 2 (STEP 8) FIXES: Tricky scam patterns
    # =========================================================================
    if "still your number" in text:
        return True
    if "dropped my phone" in text:
        return True
    if "missed your call earlier" in text:
        return True
    if "parcel" in text:
        return True
    if "netflix" in text:
        return True

    # ----- add more rules above this line -----
    return False
