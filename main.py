import os

ENTRY = """Velvet Vanilla-Coffee Simmer Pot
Ingredients: 750 ml water, 3 tbsp coarsely ground coffee, 1 vanilla bean, split and seeds scraped (or 2 tsp vanilla extract), 1 tbsp cocoa nibs, 2 strips orange peel, 1 tsp brown sugar, 1/2 tsp ground cinnamon, 2 crushed cardamom pods, pinch sea salt.
1. Toast coffee, cocoa nibs, cinnamon and cardamom in a dry saucepan over low heat 60 seconds until fragrant.
2. Add water, vanilla pod and seeds, orange peel, brown sugar and salt. Bring to a bare simmer, never boil.
3. Simmer uncovered 20 minutes, topping up hot water as needed. Turn off heat and rest 5 minutes.
Scent: warm espresso softened by creamy vanilla, dark cocoa, spiced cardamom and a bright orange lift - like a quiet luxury cafe at dusk. Room scent only; do not apply to skin."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
