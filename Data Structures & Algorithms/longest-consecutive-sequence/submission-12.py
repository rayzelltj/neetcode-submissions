class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique = set(nums)
        longest = 0
        for n in unique:
            if n-1 not in unique:
                current = n
                count = 1
                while current + 1 in unique: 
                    current += 1
                    count += 1
                if count > longest: 
                    longest = count
        return longest
            
            