"""Exact checks for the cyclic triple (3,4,5). Python 3.11+, SymPy 1.14."""
from itertools import product
import sympy as s
from boundary import node


def verify(expr):
    if not expr:
        raise ArithmeticError("unexpected identity or dimension")


def matrix_and_support():
    X, Y, Z, t, r = s.symbols("X Y Z t r")
    a, b, c = 3, 4, 5
    # Enumerate the complement of -H and (a+b+c)+H using the 2-generator bound.
    f = a*b-a-b
    D = a+b+c
    semigroup = {a*i+b*j+c*k for i, j, k in product(range(f+1), repeat=3)}
    I = [n for n in range(-f, D+f+1)
         if -n not in semigroup and n-D not in semigroup]
    verify(I == [-2, -1, *range(1, 12), 13, 14])
    M = s.zeros(4, 5)
    terms = []
    for n in I:
        i, j, k = n%3, n%4, n%5
        e = n + 4*k + (-20, -5, -10, -15)[j]
        verify(e == (20 if n in (9, 13, 14) else 0))
        M[j, k] += (X, Y, Z)[i] * t**(e//20)
        terms.append((i, j, k))
    base = s.zeros(4, 5)
    for x, y, z, coeff in node():
        base[y, z] += coeff * (X, Y, Z)[x]
    verify(M.subs(t, 0) == base)
    F = X*Y*Z-Y**3-Z**3
    for i, h in enumerate((t*X-Y, t*Y-Z, -X+t*Z, -Y, -Z)):
        verify(s.expand(M[:, [j for j in range(5) if j != i]].det() - F*h) == 0)
    left = s.Matrix([[-(t+r**4), r, -r**2, r**3]])
    verify((left * M.subs({X:1+r**3, Y:r, Z:r**2})).applyfunc(s.expand).is_zero_matrix)
    print("345: support, row and column weights, all minors and left kernel OK")
    return terms


def hilbert_mod2(terms, start, stop=10):
    # Previous quotient times the last letter. Impose just the last pair
    # of relations for every basis vector of the quotient two steps back.
    ds = (3, 4, 5)
    dim = [1, ds[start]]
    mult = [[1 << i for i in range(ds[start])]]
    for length in range(2, stop+1):
        a = (start + length - 2) % 3
        b, c = (a+1)%3, (a+2)%3
        rels = [[(v[a], v[b]) for v in terms if v[c] == j]
                for j in range(ds[c])]
        width = ds[b]*dim[-1]
        pivot = {}
        for image in mult:
            for rel in rels:
                w = 0
                for i, j in rel:
                    w ^= image[i] << (j*dim[-1])
                while w:
                    bit = w.bit_length()-1
                    if bit not in pivot:
                        pivot[bit] = w ^ (1 << bit)
                        break
                    w ^= pivot[bit] | (1 << bit)
        new = width-len(pivot)
        expected = width - ds[c]*dim[-2] + (dim[-3] if length >= 3 else 0)
        verify(new == expected)
        if length < stop:
            images = []
            count = 0
            for p in range(width):
                if p not in pivot:
                    images.append(1 << count)
                    count += 1
                else:
                    v, w = 0, pivot[p]
                    while w:
                        j = w.bit_length()-1
                        v ^= images[j]
                        w ^= 1 << j
                    images.append(v)
            mult = [[images[i + j*dim[-1]] for j in range(ds[b])]
                    for i in range(dim[-1])]
        dim.append(new)
    return dim


if __name__ == "__main__":
    tensor = matrix_and_support()
    for start in range(3):
        print("start", start, "mod 2", hilbert_mod2(tensor, start))
