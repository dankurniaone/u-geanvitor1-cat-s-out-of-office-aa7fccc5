import os

ENTRY = (
    "Out of office until Sunday. My human left 5 cameras and said 'be good.' "
    "At 3:14 a.m. I found the blind spot behind the couch and rent it to the "
    "dog for 2 treats a day. The cameras saw nothing."
)


def main():
    print(ENTRY)
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(output_dir)
    targets.append("/output")
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
