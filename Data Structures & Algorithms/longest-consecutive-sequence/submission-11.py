class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #brute force: O(nlogn)
        unique_list = sorted(set(nums))
        longest = 1
        current = 1
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1

        for i in range(0, len(unique_list)-1):
            if unique_list[i+1]-unique_list[i] == 1:
                 current +=1
                 if current > longest:
                    longest = current
            else:
                current = 1
        
        return longest