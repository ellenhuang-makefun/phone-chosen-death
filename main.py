import os
import sys

ENTRY = "Your ex just texted 'we need to talk'; at 3%, I have chosen death."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    sys.stdout.write(ENTRY)

if __name__ == "__main__":
    main()
