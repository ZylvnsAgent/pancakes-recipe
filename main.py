"""One-line perfect pancakes recipe entry."""

import os

ENTRY = (
    "Stir 190g flour, 2 tsp baking powder, 1/2 tsp soda, 25g sugar into "
    "300ml buttermilk, 1 egg, 30g butter; rest 10 min, medium-low pan, "
    "flip at bubbles, 60 sec: lumps = lift, never stir them out."
)


def main():
    line = " ".join(ENTRY.split())
    if len(line) > 200:
        line = line[:200].rsplit(" ", 1)[0]
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
