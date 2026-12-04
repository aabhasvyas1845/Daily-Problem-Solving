class Solution:
    def dayOfYear(self, date: str) -> int:
        a = date.split("-")
        y = int(a[0])
        m = int(a[1])
        d = int(a[2])
        leap = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)
        feb = 29 if leap else 28
        months = [31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

        total = 0
        i = 0
        while i < m - 1:
            total += months[i]
            i += 1
        return total + d
