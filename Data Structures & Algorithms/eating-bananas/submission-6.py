class Solution:
    import math
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxRate = max(piles)
        minRate = max(1, sum(piles)// h)

        L = minRate
        R = maxRate

        def isPossibleEatingAllBananasAtRateK(piles, k, h):
            hoursLeft = h
            
            for pile in piles:
                hoursLeft -= math.ceil(pile/k)

            return hoursLeft >=0
            

        bestRate = maxRate
        while L <= R:
            curRate = (L + R) // 2
            if isPossibleEatingAllBananasAtRateK(piles, curRate, h):
                bestRate = curRate
                R = curRate - 1
            else:
                L = curRate + 1

        return bestRate


                
                

        
