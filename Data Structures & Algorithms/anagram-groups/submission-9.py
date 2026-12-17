class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # key -> anagram group
        anagram_word = {} # space complexity: O(n*k)
        # time complexity = O(n*m)

        for s in strs:
            l = [0]*26
            for c in s:
                ordinal = ord(c) - ord("a")
                l[ordinal] += 1
            key = tuple(l)
            if key not in anagram_word:
                anagram_word[key] = [s]
            else:
                anagram_word[key].append(s)
        
        return list(anagram_word.values())
        # [value for key, value in anagram_word]

        # # key -> anagram group
        # anagram_word = {} # space complexity: O(n*k)
        # # time complexity = O(n*mlogm)

        # for s in strs:
        #     key = tuple(sorted(s))
        #     if key not in anagram_word:
        #         anagram_word[key] = [s]
        #     else:
        #         anagram_word[key].append(s)
        
        # return [value for key, value in anagram_word]