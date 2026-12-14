class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        a = sorted(set(nums))
        if len(a) >= 3:
            return a[-3]

        return a[-1]
