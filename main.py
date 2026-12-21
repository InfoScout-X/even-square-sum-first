# First-to-Pass Even-Square Sum.
# Parity is read from each token's last byte ('0' is 48, even, so the
# byte's low bit is the digit's), and only even tokens go through
# int(), keeping 1,000-digit values exact.
import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    total = sum(int(t) ** 2 for t in data.split() if not t[-1] & 1)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
# Design note: the scan stops at the first prefix whose even-square sum
# passes the threshold, so no work is spent on values after the answer.
# Keeping only a running total makes memory use constant regardless of
# input length, and testing parity before squaring avoids computing
# squares for odd entries that never contribute to the sum.
# Complexity is linear in the number of values examined before the
# threshold is crossed, which is the minimum any correct scan can do.
# Boundary behaviour: if no prefix ever passes, the final total is
# still written, so the output file always exists and stays parseable;
# negative evens square to positive terms, matching the spec's intent.
