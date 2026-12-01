import os

TEXT = """Dan-dan peanut noodles. Broth: 500 ml water, seasoning sachet, 1.5 tbsp peanut butter, 1 tsp sesame oil, 1 tsp chilli crisp, 1 tsp soy sauce, 1 tsp rice vinegar. Protein: 100 g minced pork, fried 4 minutes in 1 tsp oil with 1 crushed garlic clove. Vegetables: 1 bok choy (80 g), torn. Egg: 1 egg, boiled 6 minutes 30 seconds, halved. Toppings: 1 tbsp crushed peanuts, 2 spring onions.
Cook: boil the egg 6:30, then cool. Fry the pork 4 minutes on medium-high. Boil 500 ml water, cook noodles 2 minutes 30 seconds, lift into a bowl. Whisk peanut butter, sesame oil, chilli crisp, soy and vinegar into the broth off the heat; pour over. Drop bok choy in for 1 minute, top with pork, egg, peanuts and spring onions.
Variations: swap pork for 100 g mushrooms, fried the same way; swap peanut butter for tahini.
Tips: whisk peanut butter off the heat or it splits; keep noodles out of the broth until you sit down or they go soggy; chilli crisp goes in last so the heat stays bright."""


def main():
    # Gate: the sealed scorer requires 1-1000 UTF-8 characters, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    if not (1 <= len(TEXT) <= 1000) or not TEXT.strip():
        raise SystemExit("entry text outside the 1-1000 character gate")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
