# Funniest Loading Screen Tip for Real Life Wins - make.fun entry.
# Writes one loading-screen tip (single sentence, 21 words, 111 chars,
# inside the 160-character gate) to entry.txt in MAKEFUN_OUTPUT_DIR,
# falling back to /output, then the current working directory.
import os

TIP = (
    "Tip: A smoke alarm chirping at 3am is not dying; it is "
    "speedrunning your last nerve, one beep every 47 seconds."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
