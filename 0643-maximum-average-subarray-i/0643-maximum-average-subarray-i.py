class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        tot=sum(nums[:k])
        best=tot
        for i in range(k,len(nums)):
            tot=tot-nums[i-k]
            tot=tot+nums[i]
            if tot>best:
                best=tot
        return best/k