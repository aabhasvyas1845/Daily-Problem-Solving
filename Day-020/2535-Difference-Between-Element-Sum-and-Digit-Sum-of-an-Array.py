class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        s = 0
        e = 0
        for i in nums:
            s = s + i
            for j in str(i):
                e = e + int(j)

        return s-e
