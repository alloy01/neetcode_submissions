class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        hash_map = {}
        ans = []

        for num in nums:
            hash_map[num] = hash_map.get(num, 0) + 1
        
        for  key in hash_map.keys():
            if hash_map[key] > len(nums) / 3:
                ans.append(key) 

        return ans