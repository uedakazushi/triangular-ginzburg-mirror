"""Integral unit-pivot computation for the noninvertible cubic cases.

Run with python3 code/boundary.py.  Triples list the arrows in travel order;
each signed pair in the cusp case is one relation, indexed by its z-arrow.
"""
from itertools import product


def node():
    # Entries of M_0, by y-row and z-column. X, Y, Z have indices 0, 1, 2.
    rows = ("...ZY", "ZY...", "YXZY.", ".ZYXZ")
    return [("XYZ".index(s), j, k, 1) for j, row in enumerate(rows)
            for k, s in enumerate(row) if s != "."]


def cusp(alpha):
    pairs = [((0, 2), (1, 0)), ((0, 3), (2, 0)), ((1, 1), (2, 0)),
             ((1, 2), (2, 1)), ((1, 3), (2, 2))]
    terms = [(x, y, k, sign) for k, pair in enumerate(pairs)
             for (x, y), sign in zip(pair, (1, -1))]
    if alpha:
        terms.extend([(2, 0, 0, -alpha), (2, 1, 1, -alpha)])
    return terms


def words(sizes):
    return product(*(range(d) for d in sizes))


def check(terms):
    sizes = (4, 5, 3, 4, 5)  # y z x y z
    index = {w: i for i, w in enumerate(words(sizes))}
    pivots = {}
    total = 0
    counts = []
    for pos in range(4):
        first = (pos + 1) % 3
        second = (first + 1) % 3
        missing = (first + 2) % 3
        for left in words(sizes[:pos]):
            for right in words(sizes[pos + 2:]):
                for u in range((3, 4, 5)[missing]):
                    total += 1
                    row = {}
                    for t in terms:
                        if t[missing] == u:
                            col = index[left + (t[first], t[second]) + right]
                            row[col] = row.get(col, 0) + t[3]
                    while row:
                        col = min(row)
                        value = row[col]
                        if col not in pivots:
                            if abs(value) != 1:
                                raise ArithmeticError("nonunit pivot")
                            pivots[col] = {i: v * value for i, v in row.items()}
                            break
                        for i, v in pivots[col].items():
                            row[i] = row.get(i, 0) - value * v
                            if not row[i]:
                                del row[i]
        counts.append((total, len(pivots)))
    if counts != [(180, 180), (500, 480), (1000, 885), (1180, 973)]:
        raise ArithmeticError(counts)
    return counts, len(index) - len(pivots)


if __name__ == "__main__":
    for name, terms in (("node", node()), ("cusp-0", cusp(0)), ("cusp-1", cusp(1))):
        counts, dimension = check(terms)
        print(name, counts, "dimension", dimension)
