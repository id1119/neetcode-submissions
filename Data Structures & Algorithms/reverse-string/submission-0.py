class Solution:
    def reverseString(self, s: list[str]) -> None:
        i = 0
        j = len(s)-1
        while i<j:
            a = s[i]
            s[i] = s[j]
            s[j] = a
            i+=1
            j-=1
        