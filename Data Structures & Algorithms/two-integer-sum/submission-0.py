class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for index, n in enumerate(nums):
            complement = target - n
            if complement in hashmap:
                return [hashmap[complement],index]
            else:
                hashmap[n] = index
        return []