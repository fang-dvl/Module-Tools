import sys
import os
import glob

def count_file(path):
    """Count lines, words, bytes in one file"""

    try:
        with open(path, "rb") as f:
            content = f.read()

        # byte count
        byte_count = len(content)

        # decode for text processing
        text = content.decode(errors="ignore")

        # line count
        line_count = text.count("\n")

        # word count (split by whitespace)
        word_count = len(text.split())

        return line_count, word_count, byte_count

    except FileNotFoundError:
        print(f"wc: {path}: No such file or directory")
        return None


def wc(files, show_l=False, show_w=False, show_c=False):
    total_l = total_w = total_c = 0

    for file in files:
        result = count_file(file)
        if result is None:
            continue

        l, w, c = result

        total_l += l
        total_w += w
        total_c += c

        # print per file result
        if show_l:
            print(f"{l} {file}")
        elif show_w:
            print(f"{w} {file}")
        elif show_c:
            print(f"{c} {file}")
        else:
            print(f"{l} {w} {c} {file}")

    # if multiple files, print total (like real wc)
    if len(files) > 1:
        if show_l:
            print(f"{total_l} total")
        elif show_w:
            print(f"{total_w} total")
        elif show_c:
            print(f"{total_c} total")
        else:
            print(f"{total_l} {total_w} {total_c} total")


def main():
    args = sys.argv[1:]

    show_l = False
    show_w = False
    show_c = False
    files = []

    # parse arguments
    for arg in args:
        if arg == "-l":
            show_l = True
        elif arg == "-w":
            show_w = True
        elif arg == "-c":
            show_c = True
        else:
            # support wildcard like sample-files/*
            matched = glob.glob(arg)
            if matched:
                files.extend(matched)
            else:
                files.append(arg)

    # if no file given, read stdin (simplified: skip here)
    if not files:
        return

    wc(files, show_l, show_w, show_c)


if __name__ == "__main__":
    main()