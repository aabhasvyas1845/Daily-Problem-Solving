class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        rev = str(num)[::-1]
        a = int(rev)
        b = str(a)[::-1]
        return num==b
