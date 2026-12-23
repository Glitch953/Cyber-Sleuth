import case
from engine import Game


def main():
    game = Game()
    print(case.INTRO)
    while not game.over:
        try:
            line = input(f"sami:/{game.cwd}$ ")
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if line.strip().lower() in ("quit", "exit"):
            return
        output = game.run(line)
        if output:
            print(output)
    try:
        input("press Enter to exit")    # keeps the exe window open
    except (EOFError, KeyboardInterrupt):
        pass


if __name__ == "__main__":
    main()
