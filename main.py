LINE = (
    "I didn't vanish: I moved in with the taxi driver, who keeps me in his "
    "back seat all year, while you only remember me when the sky cries and "
    "shake me like a wet rug."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
