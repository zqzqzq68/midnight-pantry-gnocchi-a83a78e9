from pathlib import Path

CARD = """CRISPY GNOCCHI, WHITE BEANS, SUN-DRIED TOMATO
Serves 1. One pan, 12 minutes.
Need: 200g shelf-stable gnocchi; 120g canned white beans, drained;
6 sun-dried tomatoes in oil, torn, plus 1 tbsp oil; 1/2 tsp each
garlic powder, smoked paprika; 1/4 tsp chilli; 80g frozen peas;
2 tbsp grated hard cheese; 1 tsp lemon juice; 1/2 tsp salt; pepper.
1. Heat oil in a non-stick pan, medium-high. Gnocchi in one
layer; leave 3 minutes so a crust forms.
2. Turn once; add beans, tomatoes, peas, salt. Fry 3 minutes,
shaking twice, until golden and crisp-edged.
3. Lower heat; garlic, paprika, chilli, 30 seconds. Add 3 tbsp
water; scrape up the browned bits.
4. Off heat: lemon, cheese, pepper. Toss 20 seconds to a
glossy, smoky coating.
Crisp shells, creamy beans, sweet peas, tangy heat:
a proper dinner from tins and packets.
Pro tip: never boil gnocchi first; frying dry makes the crust,
the late water steams centres tender. Peas swap for sweetcorn.
"""


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(CARD, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
