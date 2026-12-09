class Solution:
    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
        tests = minutesToTest // minutesToDie
        base = tests + 1
        pigs = 0
        capacity = 1

        while capacity < buckets:
            capacity = capacity*base
            pigs = pigs+1
        
        return pigs
