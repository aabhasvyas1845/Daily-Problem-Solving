class Solution:
    def digitCount(self, num: str) -> bool:
        for i in range(len(num)):
            a = int(num[i])
            b = num.count(str(i))
            if b != a:
                return False
        return True
