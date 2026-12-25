class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) < 1:
            return 0 

        ans = 1
        nums.sort()
        streak = 1

        for i in range(len(nums) - 1):
            if  nums[i + 1] == nums[i]:
                continue
            elif nums[i + 1] == nums[i] + 1:
                streak += 1 
            else:
                streak = 1
            ans = max(streak, ans)

        
        return ans
        
        