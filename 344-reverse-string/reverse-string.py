class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        first = 0
        last = len(s)-1
        while last > first:
            s[first],s[last] = s[last],s[first]
            first += 1
            last -=1
        return s
        