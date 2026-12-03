class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        shorterDict = {}
        for right, char in enumerate(s1):
            if char not in shorterDict:
                shorterDict[char] = 0
            shorterDict[char]+=1
        testDict = {}
        left = 0
        for right,char in enumerate(s2):
            if char not in testDict:
                testDict[char]= 0
            testDict[char]+=1
            if right-left+1 > len(s1):
                testDict[s2[left]] -= 1
                if testDict[s2[left]] == 0:
                    del testDict[s2[left]]
                left +=1
            if testDict == shorterDict:
                return True
        return False