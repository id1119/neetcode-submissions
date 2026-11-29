class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        count = 0
        maxCount = 0
        substring = set()
        stringPointer = 0
        for i, char in enumerate(s):
            if char in substring:
                if count > maxCount:
                    maxCount = count
                for j in range(stringPointer, i):
                    stringPointer += 1
                    if s[j] == char:
                        break
                    substring.remove(s[j])
                    count -=1
            else:
                substring.add(char)
                count += 1
        if count>maxCount:
            return count
        return maxCount