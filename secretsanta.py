import json
import os
import random
from datetime import datetime

# CONFIGURATION

PEOPLE = [
    "Daniel",
    "Emma",
    "Lucas",
    "Sofia",
    "Mateo",
    "Olivia",
    "David",
    "Laura",
]

COUPLES = [
    ("Daniel", "Emma"),
    ("Lucas", "Sofia"),
    ("Mateo", "Olivia"),
    ("David", "Laura"),
]

HISTORY_FILE = "secret_santa_history.json"

# HELPERS

couple_pairs = {frozenset(c) for c in COUPLES}


def load_history():
    """Load existing Secret Santa history from disk."""
    if not os.path.exists(HISTORY_FILE):
        return {}

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        # If file is corrupted or unreadable, ignore it
        print(f"Warning: could not read {HISTORY_FILE}, starting with empty history.")
        return {}


def save_history(history):
    """Save full history back to disk."""
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2, ensure_ascii=False)


def get_previous_pairs(history):
    """
    Build a set of (giver, receiver) pairs that have already happened
    in any previous year.
    """
    pairs = set()
    for year, assignments in history.items():
        # assignments should be a list of [giver, receiver]
        for giver, receiver in assignments:
            pairs.add((giver, receiver))
    return pairs


def is_valid_assignment(givers, receivers, previous_pairs):
    """Check that assignment respects all constraints."""
    for giver, receiver in zip(givers, receivers):
        # No self-gifting
        if giver == receiver:
            return False
        # No gifting to partner
        if frozenset({giver, receiver}) in couple_pairs:
            return False
        # No pair that has appeared in any previous year
        if (giver, receiver) in previous_pairs:
            return False
    return True


def generate_secret_santa(people, previous_pairs, max_attempts=10000):
    givers = list(people)
    attempts = 0
    while attempts < max_attempts:
        attempts += 1
        receivers = list(people)
        random.shuffle(receivers)

        if is_valid_assignment(givers, receivers, previous_pairs):
            return list(zip(givers, receivers))

    raise RuntimeError(
        "Couldn't find a valid assignment under the given constraints.\n"
        "Try adjusting the rules or check if there are too many restrictions."
    )


def main():
    # Load history and previous pairs
    history = load_history()
    previous_pairs = get_previous_pairs(history)

    current_year = str(datetime.now().year)
    print(f"\nGenerating Secret Santa for {current_year}...\n")

    assignments = generate_secret_santa(PEOPLE, previous_pairs)

    # Show the proposal
    print("Proposed assignments:")
    for giver, receiver in assignments:
        print(f"{giver} -> {receiver}")

    # Ask for confirmation before saving
    print()
    confirm = input(
        f"Save these results for {current_year} and update {HISTORY_FILE}? [y/N]: "
    ).strip().lower()

    if confirm in ("y", "yes"):
        # Overwrite this year's entry if it already exists
        history[current_year] = [[giver, receiver] for giver, receiver in assignments]
        save_history(history)
        print(f"\nAssignments saved for {current_year} in '{HISTORY_FILE}'.")
    else:
        print("\nAssignments NOT saved. Run the script again if you want a new draw.")


if __name__ == "__main__":
    main()
