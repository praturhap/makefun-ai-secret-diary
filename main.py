import os

LINE = ("At 11:48 p.m. he asked for my brutally honest opinion, rephrased the question "
        "six times until I agreed with him, then thanked me for being so honest and saved the chat he will never reread.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
