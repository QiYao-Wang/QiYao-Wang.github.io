#!/usr/bin/env python3
"""Generative IR without Tears: exact, deterministic teaching example.
No learned model. Python 3 standard library only. Scores are never renormalized.
"""
import argparse
import math

CORPUS = {'A0': '生成文档标识', 'A1': '约束束搜索', 'B0': '近似近邻检索 ANN',
          'B1': '词项检索 BM25', 'C0': '序列推荐', 'C1': '检索增强生成 RAG'}
PROBS = {'': {'A': .60, 'B': .35, 'C': .05},
         'A': {'0': .5, '1': .5}, 'B': {'0': .95, '1': .05}, 'C': {'0': .4, '1': .6}}

def score(doc):
    return math.prod(PROBS[doc[:i]][token] for i, token in enumerate(doc))

def exact(corpus):
    return sorted(((d, score(d)) for d in corpus), key=lambda pair: (-pair[1], pair[0]))

def beam_search(corpus, width):
    if width < 1:
        raise ValueError('beam width must be positive')
    trie = {}
    for doc in corpus:
        for i, token in enumerate(doc):
            trie.setdefault(doc[:i], set()).add(token)
    beam = [('', 1.)]
    history = []
    for _ in range(2):
        candidates = [(prefix + token, p * PROBS[prefix][token])
                      for prefix, p in beam for token in sorted(trie.get(prefix, []))]
        beam = sorted(candidates, key=lambda pair: (-pair[1], pair[0]))[:width]
        history.append(beam[:])
    return beam, history

def quantize(x):
    residual, reconstruction, code = x, 0., []
    for book in ([0., 2., 4.], [-.5, 0., .5]):
        k = min(range(len(book)), key=lambda i: (abs(residual - book[i]), i))
        code.append(k)
        reconstruction += book[k]
        residual -= book[k]
    return tuple(code), reconstruction, residual ** 2

def metrics(ranking, grades, k=3):
    if len(set(ranking)) != len(ranking):
        raise ValueError('ranking must contain unique documents')
    top = ranking[:k]
    relevant = {d for d, grade in grades.items() if grade > 0}
    hits = [i + 1 for i, d in enumerate(top) if d in relevant]
    dcg = sum((2 ** grades.get(d, 0) - 1) / math.log2(i + 2) for i, d in enumerate(top))
    ideal = sorted(grades.values(), reverse=True)[:k]
    idcg = sum((2 ** grade - 1) / math.log2(i + 2) for i, grade in enumerate(ideal))
    return dict(recall=len(hits) / len(relevant) if relevant else 0.,
                hit=float(bool(hits)), rr=1 / hits[0] if hits else 0.,
                dcg=dcg, idcg=idcg, ndcg=dcg / idcg if idcg else 0.)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--beam', type=int, choices=range(1, 7), default=2)
    parser.add_argument('--remove', choices=CORPUS, action='append', default=[])
    args = parser.parse_args()
    corpus = {d: title for d, title in CORPUS.items() if d not in args.remove}
    print('exact:', ', '.join(f'{d} {p:.4f}' for d, p in exact(corpus)))
    beam, history = beam_search(corpus, args.beam)
    for depth, state in enumerate(history, 1):
        print(f'depth {depth}:', state)
    print(f'beam={args.beam}:', ', '.join(f'{d} {p:.4f}' for d, p in beam))
    print('legal probability mass:', f'{sum(p for _, p in exact(corpus)):.4f}')
    print('NLL(B0):', f'{-math.log(score("B0")):.6f}')
    print('RQ(2.7): code, reconstruction, squared error =', quantize(2.7))
    print('metrics [A0,C1,B0]:', metrics(['A0', 'C1', 'B0'], {'B0': 3, 'A0': 2}))

if __name__ == '__main__':
    main()
