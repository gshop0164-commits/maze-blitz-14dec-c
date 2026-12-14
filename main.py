import os

# Variant C: bidirectional breadth-first search on bitsets.
# The whole maze becomes one Python int (one bit per cell, first cell
# least significant so early frontiers stay small ints, built by
# translating '#' to '0' and everything else to '1', reversing, and
# parsing base 2 in C). Expanding a BFS layer is
# four big-int shifts and a few AND/ORs, all in C, instead of a
# Python-level loop over cells. The search grows from both 'S' and
# 'E', always expanding whichever frontier holds fewer cells, so
# open grids meet after about half the layers and a sealed pocket
# is exhausted almost immediately. Column masks stop the horizontal
# shifts from wrapping between rows. When a freshly expanded layer
# first touches the other side's visited set, the two distances sum
# to the exact shortest path: the visited sets were disjoint before
# the expansion, so no shorter path can exist.

# bytes.translate table: '#' (35) -> '0', every other byte -> '1'.
_TABLE = b"1" * 35 + b"0" + b"1" * 220


def solve(data):
    tokens = data.split()
    t = int(tokens[0])
    idx = 1
    answers = []
    table = _TABLE
    for _ in range(t):
        rows = int(tokens[idx])
        cols = int(tokens[idx + 1])
        idx += 2
        grid = b"".join(tokens[idx:idx + rows])
        idx += rows
        size = rows * cols
        open_mask = int(grid.translate(table)[::-1], 2)
        # Bits of the first column sit at multiples of cols; bits of
        # the last column are that pattern shifted up by cols - 1.
        first_col = ((1 << size) - 1) // ((1 << cols) - 1)
        # A right step (<< 1) must not land in the first column, a
        # left step (>> 1) must not land in the last column.
        open_right = open_mask & ~first_col
        open_left = open_mask & ~(first_col << (cols - 1))
        front_s = 1 << grid.find(83)  # 'S'
        front_e = 1 << grid.find(69)  # 'E'
        seen_s = front_s
        seen_e = front_e
        dist_s = 0
        dist_e = 0
        size_s = 1
        size_e = 1
        answer = -1
        while True:
            if size_s <= size_e:
                front_s = (
                    ((front_s << 1) & open_right)
                    | ((front_s >> 1) & open_left)
                    | (((front_s << cols) | (front_s >> cols)) & open_mask)
                ) & ~seen_s
                if not front_s:
                    break
                dist_s += 1
                if front_s & seen_e:
                    answer = dist_s + dist_e
                    break
                seen_s |= front_s
                size_s = front_s.bit_count()
            else:
                front_e = (
                    ((front_e << 1) & open_right)
                    | ((front_e >> 1) & open_left)
                    | (((front_e << cols) | (front_e >> cols)) & open_mask)
                ) & ~seen_e
                if not front_e:
                    break
                dist_e += 1
                if front_e & seen_s:
                    answer = dist_s + dist_e
                    break
                seen_e |= front_e
                size_e = front_e.bit_count()
        answers.append(str(answer))
    return "\n".join(answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
