class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        characters1 = {}
        for i in range(len(s)):
            characters1[s[i]] = characters1.get(s[i], 0) + 1

        characters2 = {}
        for i in range(len(t)):
            characters2[t[i]] = characters2.get(t[i], 0) + 1
        return (characters1 == characters2)
        
