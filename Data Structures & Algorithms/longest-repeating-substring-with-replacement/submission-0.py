class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        freq = {}
        maxLen = 0
        for right, char in enumerate(s):
            if char not in freq:
                freq[char] = 0
            freq[char] += 1
            while right - left + 1 - max(freq.values()) > k:
                freq[s[left]]-=1
                left += 1
            maxLen = max(maxLen, right - left + 1)
        return maxLen
            
            