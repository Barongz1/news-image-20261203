import os
import shutil
import sys

MAX_BYTES = 1048576  # the gate allows at most 1 MiB


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "news.jpg")
    # Fail loudly instead of submitting an entry the gate would refuse.
    if not os.path.isfile(src):
        sys.exit("news.jpg is missing from the entry")
    size = os.path.getsize(src)
    if size == 0:
        sys.exit("news.jpg is empty")
    if size > MAX_BYTES:
        sys.exit("news.jpg is %d bytes, over the 1 MiB limit" % size)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
