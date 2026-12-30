# Bus-stop one-sentence excuse: Rosa bought the route, so the bus obeys Rosa.
# QC pred76% [68-84]; sentence unchanged since builder commit c9c0184.
import os

SENTENCE = "Rosa bought my route after 214 late fares, renamed your stop Rosa Only, so I obeyed: new owner, new rules."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
