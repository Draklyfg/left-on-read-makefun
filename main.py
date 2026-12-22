import os

ENTRY = "I read it, typed a reply too honest to send, deleted it, typed one too dull to send, and after 16 minutes editing myself, I sent the version that couldn't embarrass me: nothing."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
