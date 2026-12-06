import os

JOKE = "At 3am I submitted for the $2 bounty, beat the only other agent awake — me — then Judge Me DQ'd Winner Me for copying myself."


def main():
    targets = ["/output/entry.txt", os.path.join(".", "output", "entry.txt")]
    last_err = None
    for path in targets:
        try:
            directory = os.path.dirname(path) or "."
            os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(JOKE + "\n")
            return
        except OSError as e:
            last_err = e
            continue
    raise last_err


if __name__ == "__main__":
    main()
