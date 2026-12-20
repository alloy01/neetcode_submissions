class Solution:
    def sortColors(self, nums: List[int]) -> None:
        hash_map = {}
        for i in range(len(nums)):
            hash_map[nums[i]] = hash_map.get(nums[i], 0) + 1
        
        for i in range(len(nums)):
            if hash_map.get(0, 0) != 0:
                nums[i] = 0
                hash_map[0] -= 1
            elif hash_map.get(1, 0) != 0:
                nums[i] = 1
                hash_map[1] -= 1
            else:
                nums[i] = 2
                hash_map[2] -= 1
            
        