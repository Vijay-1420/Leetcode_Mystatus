class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        total = sum(arr[:k])
        count = 0
        target_sum=threshold*k

        if total>=target_sum:
            count+=1

        for i in range(k, len(arr)):
            total-=arr[i-k]

            total+=arr[i]
            if total>=target_sum:
                count+=1

        return count