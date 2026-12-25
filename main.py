"""Write the one-line ramen recipe."""
import os

LINE = 'Scorch 2 tbsp miso 30 sec, add 1L chicken stock, ginger, garlic and shiitake, simmer 20 min, add 1 tbsp soy and sesame oil, cook fresh ramen 2 min, top with a 6.5-min egg, scallions and chili crisp.'
assert 1 <= len(LINE) <= 200
assert "\n" not in LINE

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
