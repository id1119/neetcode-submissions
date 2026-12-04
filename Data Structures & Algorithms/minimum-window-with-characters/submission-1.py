class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s) or not t:
            return ""

        tDict, testDict = {}, {}

        for char in t:
            if char not in tDict:
                tDict[char] = 0
            tDict[char] += 1

        left = 0
        minLen = float("inf")
        start = 0

        need = len(tDict)
        have = 0

        for right, char in enumerate(s):

            if char in tDict:
                if char not in testDict:
                    testDict[char] = 0
                testDict[char] += 1

                if testDict[char] == tDict[char]:
                    have += 1

            while have == need:

                if right - left + 1 < minLen:
                    minLen = right - left + 1
                    start = left

                if s[left] in tDict:
                    testDict[s[left]] -= 1

                    if testDict[s[left]] < tDict[s[left]]:
                        have -= 1

                left += 1

        if minLen == float("inf"):
            return ""

        return s[start:start + minLen]