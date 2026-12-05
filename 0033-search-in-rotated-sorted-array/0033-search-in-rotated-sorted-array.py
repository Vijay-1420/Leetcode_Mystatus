class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l,r=0,len(nums)-1
        while l<=r:
            n=(l+r)//2
            if nums[n]==target:
                return n
            if nums[l]<=nums[n]:
                if nums[l]<=target<nums[n]:
                    r=n-1
                else:
                    l=n+1
            else:
                if nums[n]<target<=nums[r]:
                    l=n+1
                else:
                    r=n-1
        return -1