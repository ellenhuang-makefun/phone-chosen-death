"""Your Phone at 3%: one-line comedy entry.

Writes the single entry line to entry.txt in the output directory.
The grader reads /output/entry.txt; OUTPUT_DIR overrides it locally.
"""

import os


LINE = "Your ex just texted 'we need to talk'; at 3%, I have chosen death."



def check_line(line):
    """The gate takes UTF-8 text of 1 to 140 characters, not blank."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if len(line) > 140:
        raise ValueError("entry line is over 140 characters")
    return line



def output_dir():
    return os.environ.get("OUTPUT_DIR", "/output")



def write_entry(directory, line):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    return path



def main():
    line = check_line(LINE)
    write_entry(output_dir(), line)



if __name__ == "__main__":
    main()
