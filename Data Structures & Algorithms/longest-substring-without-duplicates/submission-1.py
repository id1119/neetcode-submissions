class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        letters = set()
        maxLen = 0
        for right, char in enumerate(s):
            while char in letters:
                letters.remove(s[left])
                left+=1
            letters.add(char)
            maxLen = max(maxLen, len(letters))
        return maxLen