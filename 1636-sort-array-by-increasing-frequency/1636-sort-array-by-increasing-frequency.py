class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        count={}
        for n in nums:
            count[n]=count.get(n,0)+1
        nums.sort(key=lambda x:(count[x],-x))

        return nums