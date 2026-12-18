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


def check(terms, start=1, length=5, dims=(3, 4, 5)):
    sizes = tuple(dims[(start + i) % 3] for i in range(length))
    index = {w: i for i, w in enumerate(words(sizes))}
    pivots = {}
    total = 0
    counts = []
    for pos in range(length - 1):
        first = (pos + start) % 3
        second = (first + 1) % 3
        missing = (first + 2) % 3
        for left in words(sizes[:pos]):
            for right in words(sizes[pos + 2:]):
                for u in range(dims[missing]):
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
    if dims == (3, 4, 5) and (start, length) == (1, 5) and counts != [(180, 180), (500, 480), (1000, 885), (1180, 973)]:
        raise ArithmeticError(counts)
    return counts, len(index) - len(pivots)


def normalized(b, model):
    """Relations in the multiplication kernel for nu_*O(b-1)."""
    rels = [[(1, j+1), (2, j)] for j in range(b-1)]
    if model == "node":
        rels += [[(0, j), (1, j-1), (2, j+1)] for j in range(1, b-1)]
    elif model in ("cusp-0", "cusp-1"):
        rels += [[(0, j+2), (1, j)] + ([(2, j)] if model == "cusp-1" else [])
                 for j in range(b-2)]
    else:
        raise ValueError(model)
    return [(x, y, z, 1 if i == 0 else -1) for z, rel in enumerate(rels)
            for i, (x, y) in enumerate(rel)]


def check_family(b, model):
    terms = normalized(b, model)
    sizes = (3, b, 2*b-3)
    corners = [[check(terms, (i+1) % 3, 3+j-i, sizes)[1] for j in range(3)]
               for i in range(3)]
    # U^{-1} U^t U^{-1} for the order y,z,x
    c, v = sizes[2], b*sizes[2] - 3
    U = [[1, -b, 3], [0, 1, -c], [0, 0, 1]]
    A = [[1, b, v], [0, 1, c], [0, 0, 1]]
    euler = [[sum(A[i][s] * U[t][s] * A[t][j] for s in range(3)
                  for t in range(3)) for j in range(3)] for i in range(3)]
    defect = [[corners[i][j] - euler[i][j] for j in range(3)] for i in range(3)]
    if defect != [[0, 0, 3], [0, 0, 0], [0, 0, 0]]:
        raise ArithmeticError((b, model, corners, defect))
    print(b, model, "length 5", corners[0][2], "difference", defect[0][2], flush=True)


if __name__ == "__main__":
    for name, terms in (("node", node()), ("cusp-0", cusp(0)), ("cusp-1", cusp(1))):
        counts, dimension = check(terms)
        print(name, counts, "dimension", dimension)
        # The x-cut puts the old vertices (1,2,0) in this order.
        corners = [[check(terms, (i+1) % 3, 3+j-i)[1] for j in range(3)]
                   for i in range(3)]
        if corners != [[36, 63, 227], [11, 20, 72], [3, 7, 27]]:
            raise ArithmeticError(corners)
        print("cut degree one, H^0 by start and end", corners)
    for b in range(3, 13):
        for model in ("node", "cusp-0", "cusp-1"):
            check_family(b, model)
