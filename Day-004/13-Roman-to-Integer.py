class Solution(object):
    def romanToInt(self, s):
        value = 0
        prev = 0

        for i in s:
            if i == "I":
                current = 1
            elif i == "V":
                current = 5
            elif i == "X":
                current = 10
            elif i == "L":
                current = 50
            elif i == "C":
                current = 100
            elif i == "D":
                current = 500
            elif i == "M":
                current = 1000

            if current > prev:
                value = value + current - 2 * prev
            else:
                value = value + current

            prev = current

        return value
