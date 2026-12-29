class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numMap = {}

        for i in range (len(nums)):
            numMap[nums[i]] = i

        for i in range (len(nums)):
            y = nums[i]
            x = target - y
            if x in numMap and numMap[x] != i:
                return [i,numMap[x]]