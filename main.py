# Entry for "Pitch the 1 kg High-Protein Pizza" — a make.fun recipe pitch.
import os

TEXT = "THE 1 KG PROTEIN PIZZA: 62 g of protein and it still eats like a Friday night. Dough: 200 g flour kneaded with 150 g strained Greek yogurt and 1 tsp baking powder — no rise, no waiting. Sauce: 120 g tomato passata with oregano and one crushed garlic clove. The protein stack: 150 g mozzarella, 100 g cooked chicken breast torn rough, 60 g turkey ham, and 30 g of parmesan snow over everything. Bake at your oven's maximum, 250°C, for 12 minutes, until the crust blisters and the cheese freckles. Slice it into four and try to stop at two."
LIMIT = 600


def entry() -> str:
    text = TEXT.strip()
    assert text, "pizza pitch must not be empty"
    assert len(text) <= LIMIT, "pizza pitch is over the 600 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
