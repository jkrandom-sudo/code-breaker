"""Core logic for Code Breaker."""
import random

DIGITS = "0123456789"
DIFFICULTY_CONFIG = {
    "easy": {"length": 3, "tries": 8, "unique": True, "bonus": 1},
    "normal": {"length": 4, "tries": 10, "unique": True, "bonus": 2},
    "hard": {"length": 5, "tries": 12, "unique": False, "bonus": 3},
}


def config(difficulty):
    return DIFFICULTY_CONFIG.get(difficulty, DIFFICULTY_CONFIG["normal"])


def make_secret(difficulty, rng=None):
    rng = rng or random
    cfg = config(difficulty)
    if cfg["unique"]:
        return "".join(rng.sample(DIGITS, cfg["length"]))
    return "".join(rng.choice(DIGITS) for _ in range(cfg["length"]))


def validate_guess(guess, difficulty):
    cfg = config(difficulty)
    guess = guess.strip()
    if len(guess) != cfg["length"]:
        return False
    if not guess.isdigit():
        return False
    if cfg["unique"] and len(set(guess)) != len(guess):
        return False
    return True


def guess_validation_error(guess, difficulty):
    """Return a specific error key for an invalid guess, or None if valid."""
    cfg = config(difficulty)
    guess = guess.strip()
    if not guess:
        return "invalid_empty"
    if len(guess) != cfg["length"]:
        return "invalid_length"
    if not guess.isdigit():
        return "invalid_digits"
    if cfg["unique"] and len(set(guess)) != len(guess):
        return "invalid_duplicate"
    return None


def feedback(secret, guess):
    exact = sum(a == b for a, b in zip(secret, guess))
    secret_counts = {}
    guess_counts = {}
    for s, g in zip(secret, guess):
        secret_counts[s] = secret_counts.get(s, 0) + 1
        guess_counts[g] = guess_counts.get(g, 0) + 1
    total_matches = sum(min(secret_counts.get(d, 0), guess_counts.get(d, 0)) for d in DIGITS)
    misplaced = total_matches - exact
    return exact, misplaced


def is_solved(secret, guess):
    return secret == guess


def hint(secret, revealed):
    for idx, digit in enumerate(secret):
        if idx not in revealed:
            revealed.add(idx)
            return idx, digit
    return None


def masked_secret(secret, revealed):
    return "".join(d if i in revealed else "?" for i, d in enumerate(secret))


def score_for(difficulty, tries_left, hints_used, solved=True):
    if not solved:
        return 0
    base = 50 + tries_left * 10 - hints_used * 15
    return max(1, base) * config(difficulty)["bonus"]
