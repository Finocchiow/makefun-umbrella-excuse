LINE = (
    "I didn't vanish: I moved in with the taxi driver. He keeps me in the "
    "back seat all year; you only remember me once the sky starts crying, "
    "then shake me like a wet rug."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
