import unittest,itertools,random
from lcs import ALGORITHMS,is_subsequence

def oracle(x,y):
    for k in range(len(x),-1,-1):
        if any(is_subsequence(''.join(z),y) for z in itertools.combinations(x,k)): return k

class TestLCS(unittest.TestCase):
    def check(self,x,y):
        expected=oracle(x,y)
        for name,fn in ALGORITHMS.items():
            with self.subTest(algorithm=name,x=x,y=y):
                z=fn(x,y)
                self.assertTrue(is_subsequence(z,x) and is_subsequence(z,y))
                self.assertEqual(len(z),expected)
                self.assertEqual(len(fn(y,x)),expected)
    def test_examples(self):
        for x,y in [('',''),('','a'),('a',''),('ABC','ABC'),('ABC','XYZ'),('a','b'),('a','a'),('ab','a'),('aaaa','aa'),('ab','ba'),('ABCBDAB','BDCABA'),('123','213'),('á🙂é','🙂é'),('abcde','ace'),('AAAAAA','BBBBBB')]: self.check(x,y)
    def test_exhaustive(self):
        strings=[''.join(p) for k in range(5) for p in itertools.product('AB',repeat=k)]
        for x,y in itertools.product(strings,repeat=2): self.check(x,y)
    def test_random(self):
        r=random.Random(42)
        for _ in range(50): self.check(''.join(r.choices('ABCD',k=r.randrange(9))),''.join(r.choices('ABCD',k=r.randrange(9))))
