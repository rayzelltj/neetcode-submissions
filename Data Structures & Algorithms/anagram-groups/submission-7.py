class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}   # anagram -> []
        output = []
        for s in strs:
            if str(sorted(s)) in seen:
                seen[str(sorted(s))].append(s)
            else:
                seen[str(sorted(s))] = [s]
        for key, value in seen.items():
            output.append(value)
        return output
