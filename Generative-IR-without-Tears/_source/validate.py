import importlib.util
import math
from pathlib import Path
spec = importlib.util.spec_from_file_location('toy', Path(__file__).parents[1] / 'examples/toy_retrieval.py')
toy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(toy)
assert math.isclose(sum(toy.score(d) for d in toy.CORPUS), 1)
assert toy.exact(toy.CORPUS)[0][0] == 'B0'
assert toy.beam_search(toy.CORPUS, 1)[0][0][0] == 'A0'
assert toy.beam_search(toy.CORPUS, 2)[0][0][0] == 'B0'
assert toy.beam_search(toy.CORPUS, 6)[0] == toy.exact(toy.CORPUS)
remaining = set(toy.CORPUS) - {'B0'}
assert math.isclose(dict(toy.beam_search(remaining, 6)[0])['B1'], .0175)
assert math.isclose(sum(p for _, p in toy.exact(remaining)), .6675)
assert toy.beam_search({}, 2)[0] == []
code, recon, err = toy.quantize(2.7)
assert code == (1, 2) and recon == 2.5 and math.isclose(err, .04)
m = toy.metrics(['A0','C1','B0'], {'B0':3,'A0':2})
assert m['recall'] == m['hit'] == m['rr'] == 1 and m['dcg'] == 6.5
assert math.isclose(m['ndcg'], 6.5 / (7 + 3 / math.log2(3)))
assert toy.metrics(['B0','A0'], {'B0':3,'A0':2})['ndcg'] == 1
assert toy.metrics(['B1'], {'B0':3})['rr'] == 0
print('Core numerical and search checks passed')
