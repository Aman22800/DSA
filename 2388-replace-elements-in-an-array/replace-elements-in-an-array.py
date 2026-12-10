class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp = {}

        for i in range(len(nums)):
            mp[nums[i]] = i

        for key, value in operations:
            idx = mp[key]
            nums[idx] = value
            del mp[key]
            mp[value] = idx

        return nums