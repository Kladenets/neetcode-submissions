class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # return the indices of the two elements that add to target
        # return the smaller index first
        # there are always one pair of indices that justify the condition
        # the indices are distinct
        # target is +/- 10,000,000
        # 2 <= nums.length <= 10000

        # can we in one pass, surely
        # as we iterate, we know the value we're looking for at each index -> target-nums[i]
        # so if we save that index in an array with that difference as the key, we can check
        # each subsequent item to see if comp[nums[i]] exists, if it does we're done, if not
        # we save it

        comp = {}
        for index, num in enumerate(nums):
            if num in comp:
                return [comp[num], index]
            
            comp[target-num] = index
    