class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cnt = 0
        elem = nums[0]

        for num in nums:
            if cnt == 0:
                elem = num

            if num == elem:
                cnt += 1
            else:
                cnt -= 1

        return elem