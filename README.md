# LogicVault

**Author:** RajdeepSinh

LogicVault is a text-based Python escape-room game. Escape four randomly generated
challenges in order, and finish quickly to earn a place on the leaderboard.

## Run the game

Requires Python 3; no third-party packages are needed.

```powershell
python main.py
```

Choose **1** to start, **2** to view the leaderboard, or **3** to exit. Type
`quit` at any room prompt to leave without saving a score. Each incorrect or
invalid room answer adds a 10-second penalty.

## Rooms

1. **Prime Door** — find the next prime after a randomly chosen number.
2. **Fibonacci Lock** — complete a randomly sized Fibonacci sequence.
3. **Triangle Gate** — identify the only right-angled triangle among three choices.
4. **Secret File** — find the unique word that occurs exactly three times in
   `clues.txt`.

The escape time is the time spent playing plus penalties. Completed scores,
including the date, are saved in `leaderboard.txt`; the menu displays the five
fastest times.

## Project files

- `main.py` — menu, game flow, timer, score storage, and leaderboard.
- `rooms.py` — puzzle generation and room helper functions.
- `player.py` — `Player` class and penalty/time tracking.
- `clues.txt` — Room 4 source text.
- `leaderboard.txt` — saved scores (initially empty).
- `screenshots/` — sample output for each room and the leaderboard.

The project demonstrates loops, conditions, functions, lists, tuples,
dictionaries, classes, modules, `random`, `time`, `datetime`, file handling,
and exception handling.

## Screenshots

The images below show a scripted play-through, including one wrong answer and
its time penalty.

![Room 1 - Prime Door](screenshots/room_1_prime_door.png)
![Room 2 - Fibonacci Lock](screenshots/room_2_fibonacci_lock.png)
![Room 3 - Triangle Gate](screenshots/room_3_triangle_gate.png)
![Room 4 - Secret File](screenshots/room_4_secret_file.png)
![Top 5 leaderboard](screenshots/leaderboard.png)
