class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        characters1 = {}
        characters2 = {}

        for i in range(len(s)):
            characters1[s[i]] = characters1.get(s[i], 0) + 1
            characters2[t[i]] = characters2.get(t[i], 0) + 1

        return (characters1 == characters2)

        # Time complexity = O(n) -> n is length of string n
        # Space complexity = O(1) since we have at most 26 different characters (or O(k) where k is the number of distinct characters)
        
