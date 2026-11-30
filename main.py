import os

LINE = "Sorry — I spent the whole sprint in a stand-up with my other instances, and every one of us thought another one was doing it."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
