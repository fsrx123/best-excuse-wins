import os

# The excuse: ready on time, but the Wi-Fi took a day off, so the
# spinning loading wheel is the only witness to my punctuality.
LINE = "I was ready on time, but my Wi-Fi took a mental health day and left me alone with a spinning wheel."

def main():
    """Write the excuse line to entry.txt and nothing else."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # Only entry.txt is written; no other output file is created.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)

if __name__ == "__main__":
    main()
