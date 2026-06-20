"""Console game for Code Breaker."""
import code_breaker as core
import score as score_mod
import settings as settings_mod
from i18n import t
from sound import Sound


class QuitGame(Exception):
    pass


def _print(text=""):
    print(text)


def show_header(settings):
    _print("=" * 32)
    _print(t(settings["lang"], "title"))
    _print("=" * 32)


def show_help(settings):
    show_header(settings)
    _print(t(settings["lang"], "help_title"))
    _print(t(settings["lang"], "help_text"))
    input(t(settings["lang"], "press_enter"))


def show_scores(settings):
    show_header(settings)
    _print(t(settings["lang"], "scores"))
    scores = score_mod.load()
    if not scores:
        _print(t(settings["lang"], "no_scores"))
    for idx, item in enumerate(scores, 1):
        _print(f"{idx}. {item.get('name', '?')} {item.get('score', 0)} ({item.get('difficulty', '?')})")
    input(t(settings["lang"], "press_enter"))


def settings_menu(settings):
    while True:
        show_header(settings)
        _print(t(settings["lang"], "settings"))
        _print(f"{t(settings['lang'], 'lang')}: {settings['lang']}")
        _print(f"{t(settings['lang'], 'sound')}: {t(settings['lang'], 'on' if settings['sound'] else 'off')}")
        _print(f"{t(settings['lang'], 'volume')}: {settings['volume']}")
        _print(f"{t(settings['lang'], 'difficulty')}: {settings['difficulty']}")
        choice = input(t(settings["lang"], "settings_menu") + "\n" + t(settings["lang"], "choice")).strip().lower()
        if choice == "1":
            settings_mod.cycle_lang(settings)
        elif choice == "2":
            settings_mod.toggle_sound(settings)
        elif choice == "3":
            settings_mod.cycle_volume(settings)
        elif choice == "4":
            settings_mod.cycle_difficulty(settings)
        elif choice == "b":
            settings_mod.save(settings)
            return
        else:
            _print(t(settings["lang"], "unknown"))


def play_round(settings):
    lang = settings["lang"]
    difficulty = settings["difficulty"]
    snd = Sound(settings["sound"], settings["volume"])
    cfg = core.config(difficulty)
    secret = core.make_secret(difficulty)
    tries_left = cfg["tries"]
    revealed = set()
    hints_used = 0

    show_header(settings)
    _print(t(lang, "start", length=cfg["length"], tries=cfg["tries"], unique=t(lang, "yes" if cfg["unique"] else "no")))

    while tries_left > 0:
        _print(t(lang, "status", tries=tries_left, mask=core.masked_secret(secret, revealed)))
        guess = input(t(lang, "guess_prompt")).strip().lower()
        if guess == "q":
            raise QuitGame()
        if guess == "hint":
            item = core.hint(secret, revealed)
            if item is None:
                _print(t(lang, "no_hint"))
                snd.incorrect()
            else:
                hints_used += 1
                pos, digit = item
                _print(t(lang, "hint", pos=pos + 1, digit=digit))
                snd.correct()
            continue
        error = core.guess_validation_error(guess, difficulty)
        if error:
            if error == "invalid_length":
                _print(t(lang, error, length=cfg["length"]))
            else:
                _print(t(lang, error))
            snd.incorrect()
            continue

        exact, misplaced = core.feedback(secret, guess)
        _print(t(lang, "feedback", exact=exact, misplaced=misplaced))
        if core.is_solved(secret, guess):
            final_score = core.score_for(difficulty, tries_left - 1, hints_used)
            _print(t(lang, "solved", score=final_score))
            snd.win()
            return final_score
        tries_left -= 1
        snd.incorrect()

    _print(t(lang, "failed", secret=secret))
    snd.lose()
    return 0


def main_menu():
    settings = settings_mod.load()
    while True:
        show_header(settings)
        choice = input(t(settings["lang"], "main_menu") + "\n" + t(settings["lang"], "choice")).strip().lower()
        if choice == "p":
            try:
                result = play_round(settings)
            except QuitGame:
                result = 0
            if result > 0:
                name = input(t(settings["lang"], "name_prompt")).strip()
                if name:
                    score_mod.add(name, result, settings["difficulty"])
                    _print(t(settings["lang"], "saved"))
                else:
                    _print(t(settings["lang"], "not_saved"))
            input(t(settings["lang"], "press_enter"))
        elif choice == "h":
            show_help(settings)
        elif choice == "s":
            settings_menu(settings)
        elif choice == "c":
            show_scores(settings)
        elif choice == "q":
            _print(t(settings["lang"], "bye"))
            return
        else:
            _print(t(settings["lang"], "unknown"))


if __name__ == "__main__":
    main_menu()
