import os

# Exactly three short rescue steps (gate: <=280 chars).
ENTRY = """1. Don't stir: spoon the pale top layer into a bowl, stopping 2 cm above the scorched base - no black bits travel.
2. Lay white bread on the hot rice, lid on 10 minutes; it drinks the burnt smell.
3. Lift off the bread, fluff with a fork so grains stay separate, serve now."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
