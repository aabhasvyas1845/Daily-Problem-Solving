class Solution:
    def reverse(self, x: int) -> int:

        neg = x < 0
        s = str(abs(x))
        rev_s = s[::-1]
        ans = int(rev_s)
        if neg:
            ans = -ans

        if ans < -(2**31) or ans > (2**31 - 1):
            return 0

        return ans
