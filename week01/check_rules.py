import csv
import sys
import spam_rules

def main():
    if len(sys.argv) > 1 and "tricky" in sys.argv[1].lower():
        filename = "tricky_messages.csv"
    else:
        filename = "messages.csv"

    print(f"Testing your rules on {filename}")

    right = 0
    total = 0
    missed_spam = []
    false_alarms = []

    try:
        with open(filename, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                msg = row["message"]
                label = row["label"].strip().lower()
                is_actual_spam = label in ["spam", "1", "true"]

                pred_spam = spam_rules.is_spam(msg)
                total += 1

                if pred_spam == is_actual_spam:
                    right += 1
                elif is_actual_spam and not pred_spam:
                    missed_spam.append(msg)
                elif not is_actual_spam and pred_spam:
                    false_alarms.append(msg)
    except FileNotFoundError:
        print(f"Error: Could not find {filename}. Make sure you are running from inside the 7 Lab Files folder.")
        sys.exit(1)

    print(f"Right: {right} out of {total}")

    if missed_spam:
        print(f"\nMISSED SPAM ({len(missed_spam)}): spam your rules let through")
        for m in missed_spam:
            print(f"  • {m}")

    if false_alarms:
        print(f"\nFALSE ALARMS ({len(false_alarms)}): normal texts your rules blocked")
        for m in false_alarms:
            print(f"  • {m}")

if __name__ == "__main__":
    main()
