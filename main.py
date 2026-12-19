import os

LINE = "I muffled Rani's 6:47 alarm on purpose: after 214 nights of drool and 9 snooze-punches a morning, I held her head down—and finally slept like I deserved."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
