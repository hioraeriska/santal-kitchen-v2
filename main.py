import os

ENTRY = (
    "Beginner's Santal 33-Inspired Perfume, 100g. Weigh (0.01g scale, amber bottle): "
    "80.0g perfumer's alcohol, 6.0g sandalwood, 2.8g cedarwood, "
    "2.6g ambroxan (10% in ethanol), 2.4g leather accord, 2.1g iris accord, "
    "1.5g violet accord, 1.1g papyrus (cypriol), 1.0g Iso E Super, "
    "0.5g cardamom (10% in ethanol) = 100.0g. Pour in the alcohol first. "
    "Stir in sandalwood, cedar, papyrus, Iso E and ambroxan until clear; then "
    "leather, iris and violet; cardamom last so its green spice stays bright. "
    "Cap and shake 10 seconds. Label with the date. Macerate 5 weeks in a dark "
    "cupboard at 18-22C, shaking gently every 2-3 days; paper-test weekly: sharp "
    "alcohol should turn creamy sandalwood, powdery iris, soft leather. Rest 2 "
    "days, filter if cloudy, bottle. Too sharp: cure 1-2 weeks more. Too powdery: "
    "next time swap 0.3g iris for sandalwood. Safety: patch-test a drop inside "
    "the elbow for 24h before wearing; do not use if it stings or reddens. "
    "Keep away from flame, eyes and children."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
