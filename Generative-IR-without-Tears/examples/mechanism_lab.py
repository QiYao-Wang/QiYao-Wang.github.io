#!/usr/bin/env python3
"""Recalculate the expanded tutorial's independent teaching examples.
Python 3 standard library. These are constructed examples, not model training.
Run: python3 mechanism_lab.py [bm25|vq|beam|loss|metrics|all]
"""
import argparse
import math
import itertools

def close(actual, expected, tolerance=1e-8):
    assert abs(actual - expected) < tolerance, (actual, expected)

def softmax(logits):
    maximum = max(logits)
    weights = [math.exp(x - maximum) for x in logits]
    return [w / sum(weights) for w in weights]

def bm25():
    idf = math.log(1 + (6 - 2 + .5) / (2 + .5))
    factors = [f * 2.2 / (f + 1.2) for f in [1, 2, 10]]
    close(factors[1], 1.375)
    print('IDF:', idf, 'tf factors:', factors)
    print('double-length document, tf=2:', 4.4 / (2 + 1.2 * 1.75))
    q, a, b = (1, 0), (2, 2), (.9, .1)
    dot = lambda u, v: sum(x * y for x, y in zip(u, v))
    cosine = lambda u, v: dot(u, v) / math.sqrt(dot(u, u) * dot(v, v))
    assert dot(q, a) > dot(q, b) and cosine(q, a) < cosine(q, b)
    print('dot:', dot(q, a), dot(q, b), 'cosine:', cosine(q, a), cosine(q, b))

def vq():
    x = (2.7, 1.2)
    books = [[(0, 0), (2, 1), (4, 2)], [(0, 0), (.5, 0), (.5, .5)]]
    residual = x
    code = []
    for book in books:
        distances = [sum((u - v) ** 2 for u, v in zip(residual, point)) for point in book]
        k = min(range(len(book)), key=lambda i: (distances[i], i))
        code.append(k)
        residual = tuple(u - v for u, v in zip(residual, book[k]))
        print('distances:', distances, 'chosen index:', k, 'residual:', residual)
    close(sum(v ** 2 for v in residual), .08)
    assert code == [1, 1]
    # Greedy residual quantization can miss the best joint combination.
    pairs = list(itertools.product([0, 2], [0, 1.1]))
    best = min(pairs, key=lambda pair: (1.1 - sum(pair)) ** 2)
    greedy_first = min([0, 2], key=lambda z: abs(1.1 - z))
    greedy_second = min([0, 1.1], key=lambda z: abs(1.1 - greedy_first - z))
    close((1.1 - greedy_first - greedy_second) ** 2, .81)
    close((1.1 - sum(best)) ** 2, 0)
    print('greedy:', (greedy_first, greedy_second), 'global best:', best)
    print('expected colliding pairs under uniform random allocation:', 1000 * 999 / (2 * 1000000))

def beam():
    # Complete, normalized three-level tree for the nonmonotonic-width example.
    probabilities = {'': {'A': .6, 'B': .4},
                     'A': {'0': .3, '1': .25, '2': .25, '3': .2},
                     'B': {'0': .5, '1': .5},
                     'A0': {'0': .99, '1': .01},
                     **{prefix: {'0': .5, '1': .5} for prefix in ['A1','A2','A3','B0','B1']}}
    for children in probabilities.values():
        close(sum(children.values()), 1)
    def search(width):
        states = [('', 1.)]
        for _ in range(3):
            expanded = [(prefix + token, score * probability)
                        for prefix, score in states for token, probability in probabilities[prefix].items()]
            states = sorted(expanded, key=lambda item: (-item[1], item[0]))[:width]
        return states
    narrow, wide = search(1), search(2)
    close(narrow[0][1], .1782)
    close(wide[0][1], .1)
    assert narrow[0][1] > wide[0][1]
    print('width 1:', narrow, 'width 2:', wide, 'width 3:', search(3))
    original = {'A0': .3, 'A1': .3, 'B1': .0175, 'C0': .02, 'C1': .03}
    mass = sum(original.values())
    close(mass, .6675)
    conditioned = {key: value / mass for key, value in original.items()}
    local = {**original, 'B1': .35}
    assert max(original, key=original.get) == max(conditioned, key=conditioned.get) == 'A0'
    assert max(local, key=local.get) == 'B1'
    print('delete B0, original:', original, 'global conditional:', conditioned, 'local:', local)

def loss():
    probabilities = softmax([2, 1, 0])
    new_probabilities = softmax([2, 1, 0, 3])
    print('contrastive probabilities:', probabilities, 'loss:', -math.log(probabilities[0]))
    print('add hard negative:', new_probabilities, 'loss:', -math.log(new_probabilities[0]))
    for delta in [0, 2, -2]:
        print('pairwise delta:', delta, 'loss:', math.log1p(math.exp(-delta)),
              'gradient magnitude:', 1 / (1 + math.exp(delta)))
    for positives in [(.8, .1), (.45, .45)]:
        print('positive probabilities:', positives,
              'average NLL:', -sum(math.log(p) for p in positives) / 2,
              'set loss:', -math.log(sum(positives)))
    # Finite difference independently verifies the softmax gradient derivation.
    logits = [math.log(p) for p in [.6, .35, .05]]
    eps = 1e-5
    gradients = []
    for i in range(3):
        plus, minus = logits[:], logits[:]
        plus[i] += eps
        minus[i] -= eps
        derivative = (-math.log(softmax(plus)[1]) + math.log(softmax(minus)[1])) / (2 * eps)
        close(derivative, [.6, -.65, .05][i], 1e-7)
        gradients.append(derivative)
    print('finite-difference gradients:', gradients)
    print('updated root probabilities:', softmax([a - .5 * g for a, g in zip(logits, gradients)]))

def metrics():
    ideal = 7 + 3 / math.log2(3)
    rows = [[2, 0, 3], [0, 2, 3], [3, 2, 0], [0, 0, 0]]
    values = []
    for grades in rows:
        ndcg = sum((2 ** grade - 1) / math.log2(i + 2) for i, grade in enumerate(grades)) / ideal
        values.append(ndcg)
        print('grades:', grades, 'NDCG:', ndcg)
    close(values[0], .7309292742059024)
    close(values[1], .606422698504514)
    close(values[2], 1)
    close(values[3], 0)
    print('macro recall:', (1 + 1 / 9) / 2, 'pooled recall:', 2 / 10)

if __name__ == '__main__':
    labs = {'bm25': bm25, 'vq': vq, 'beam': beam, 'loss': loss, 'metrics': metrics}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lab', choices=[*labs, 'all'], default='all', nargs='?')
    args = parser.parse_args()
    for name, run in labs.items():
        if args.lab in (name, 'all'):
            print('\nLAB:', name)
            run()
    print('\nAll selected numerical checks passed.')
