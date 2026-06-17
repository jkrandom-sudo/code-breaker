# Code Breaker / 破译密码

A small bilingual console Mastermind-style digit code game written with the Python standard library.

一个使用 Python 标准库编写的双语控制台数字密码破译小游戏。

## Features / 功能

- Guess a hidden digit code and receive `A/B` feedback.
- `A` means correct digit in the correct position.
- `B` means correct digit in the wrong position.
- Three difficulty levels: easy, normal, hard.
- Bilingual UI: English and Chinese.
- Persistent settings and top scores in JSON files under the user home directory.
- Optional terminal bell sound with adjustable volume.
- Unit tests for core logic, modules, and menu gameplay.

## Requirements / 环境要求

- Python 3.9+
- No third-party dependencies.

## Run / 启动

```bash
python3 game.py
```

## Test / 测试

```bash
python3 -m py_compile game.py code_breaker.py i18n.py settings.py score.py sound.py
python3 tests/run_tests.py
```

## How to Play / 玩法

1. Choose Play from the main menu.
2. Enter a digit guess with the required length.
3. Use the feedback to narrow down the secret:
   - `A`: exact digit and position.
   - `B`: right digit but wrong position.
4. Type `hint` to reveal one position, or `q` to quit the round.
5. Solve before tries run out to save your score.

## Difficulty / 难度

| Difficulty | Length | Tries | Unique digits | Score bonus |
| --- | ---: | ---: | --- | ---: |
| easy | 3 | 8 | yes | 1x |
| normal | 4 | 10 | yes | 2x |
| hard | 5 | 12 | no | 3x |

## Files / 文件

- `game.py` — console UI and menus.
- `code_breaker.py` — core game logic.
- `i18n.py` — bilingual strings.
- `settings.py` — JSON settings persistence.
- `score.py` — JSON score persistence.
- `sound.py` — terminal bell sound helper.
- `tests/` — automated unit tests.
