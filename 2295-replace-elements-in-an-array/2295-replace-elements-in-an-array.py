class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for x, y in operations:
            i = pos[x]
            nums[i] = y
            pos[y] = i
            del pos[x]

        return nums