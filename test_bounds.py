from fractions import Fraction as F
from itertools import product
import random
import unittest
from bounds import bounds


class Bounds(unittest.TestCase):
    def test_case(self):
        lo,hi=bounds([(0,6),(0,6)],[".25",".9"],(8,8),-4)
        self.assertEqual((lo.net,lo.allocation),(F("-.7"),(6,2)))
        self.assertEqual((hi.net,hi.allocation),(F("1.9"),(2,6)))

    def test_fractional_total(self):
        lo,hi=bounds([(0,6),(0,6)],[".25",".9"],("7.5","8.5"),-4)
        self.assertEqual((lo.net,hi.net),(F("-1.15"),F("2.025")))
        self.assertEqual((sum(lo.allocation),sum(hi.allocation)),(F("7.5"),F("8.5")))

    def test_positive_and_negative_preferred_total_interior(self):
        lo,hi=bounds([(0,10),(0,10)],[1,-1],(1,19))
        self.assertEqual((lo.allocation,hi.allocation),((0,10),(10,0)))

    def test_nonzero_lower_and_zero_weight(self):
        lo,hi=bounds([(2,3),(1,2)],[1,0],(4,4))
        self.assertEqual((lo.net,hi.net),(2,3))

    def test_impossible(self):
        for total in [(0,1),(16,17),(6,4)]:
            with self.assertRaises(ValueError):
                bounds([(1,5),(1,5)],[1,1],total)

    def test_300_integer_cases_against_exhaustive_allocation(self):
        rng=random.Random(612)
        for _ in range(300):
            n=rng.randint(1,5)
            low=[rng.randint(0,3) for __ in range(n)]
            high=[x+rng.randint(0,4) for x in low]
            w=[F(rng.randint(-9,9),5) for __ in range(n)]
            L,H=sorted(rng.randint(sum(low),sum(high)) for __ in range(2))
            c=F(rng.randint(-9,9),7)
            vals=[c+sum(a*b for a,b in zip(w,x))
                  for x in product(*(range(l,h+1) for l,h in zip(low,high))) if L<=sum(x)<=H]
            lo,hi=bounds(zip(low,high),w,(L,H),c)
            self.assertEqual((lo.net,hi.net),(min(vals),max(vals)))
            for s in (lo,hi):
                self.assertTrue(L<=sum(s.allocation)<=H)
                self.assertTrue(all(l<=x<=h for l,x,h in zip(low,s.allocation,high)))
                self.assertEqual(s.net,c+sum(a*b for a,b in zip(w,s.allocation)))


if __name__=="__main__":
    unittest.main()
