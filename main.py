"""Write the one-line entry for the make.fun bounty to /output/entry.txt."""
import os

LINE = "You left me dripping in that taxi, so I live with the driver now; he shakes me outside and never uses my tip to poke elevator buttons."


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
