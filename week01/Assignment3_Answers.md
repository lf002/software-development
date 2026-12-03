# Assignment 3: Build a Spam Filter With Rules

Student: Lucas Freyn  
Date: December 3, 2026

## Part 1 — Wednesday

### Step 2: Is 25/40 a good filter?
No. The filter labels every text as normal, so it misses every spam message. The score looks better than it is because the dataset contains more normal messages than spam; the filter does not catch any spam at all.

### Step 4: Rule scores
These scores are from applying each rule in sequence to the supplied `messages.csv` file. The provided file contains two messages with “winner,” so the observed score after the first rule is 27/40 (the worksheet’s example says 26/40).

| Rule | Word or phrase | Score |
|---:|---|---:|
| 1 | `winner` | 27/40 |
| 2 | `claim` | 33/40 |
| 3 | `prize` | 34/40 |
| 4 | `urgent` | 37/40 |
| 5 | `call now` | 37/40 |
| 6 | `click here` | 38/40 |

Adding the `congratulations` rule then brings the score to 40/40 with no false alarms.

### Step 5: False alarm
The message “we won the game 42 to 38” became a false alarm. The rule `if "won" in text:` checks for the letters `won` anywhere in a message, so it also matches the normal sports message. I removed that broad rule and kept the more specific `winner` rule, which does not match “won.”

### Step 6: Final result and example
Final score: **40 out of 40**.

The finished function is in `spam_rules.py`. The rule `if "winner" in text:` catches “WINNER! You have won a $1000 Walmart gift card! Call 1-800-555-0199 now.”

## Part 2 — Thursday

### Step 7: Tricky test
- Score: **10 out of 10**
- Missed spam: **0** (none)
- False alarms: **0** (none)

### Step 8: Fixes
I added not-spam exceptions for “free throw” and “making varsity” before the spam rules, so normal sports messages do not get blocked by broad spam words such as `free` or `congratulations`. I also added targeted phrase checks for scam texts such as “still your number” and “dropped my phone.” These changes produce 10/10 on the tricky messages and keep the original messages at 40/40.

### Step 9: Reflection
1. A new scam with different wording might get through because this filter looks for exact words and phrases. It does not understand the meaning of a message, so a scammer can avoid the patterns in its rules.
2. A missed spam lets a scam message reach the person. A false alarm hides a legitimate message. I think a false alarm can be worse when it hides something important and the user never checks the spam folder, though a missed financial scam can also cause serious harm.
3. A fixed list of rules cannot catch every spam text ever sent. People can keep changing the wording, adding new scams, and using ordinary words in new contexts, so the rules would need constant updates and still would not cover everything.
4. A model trained on many labeled examples could learn combinations of words and patterns and might handle new wording better than a short list of rules. It could still make mistakes, inherit gaps or bias from its examples, be harder to explain, and fail when messages differ from its training data.

## Review questions

1. The filter did well on the class messages because its rules matched patterns in that dataset. The tricky messages used different wording and placed spam-like words in normal messages, so exact keyword rules did not generalize well.
2. A missed spam is a spam message labeled as normal. A false alarm is a normal message labeled as spam.

## Test results

`python check_rules.py` → **40 out of 40**  
`python check_rules.py tricky` → **10 out of 10**

## Finished `is_spam` function

```python"""spam_rules.py Â· Your spam filter rules.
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
```

