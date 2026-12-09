"""Entry for make.fun bounty: A Dog's One-Line Yelp Review"""
import os

ENTRY = "★★★★★ The cheese that fell under the fridge three weeks ago: aged to perfection, guarded by dust, extracted via full belly-crawl — would commit crimes for it again."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
