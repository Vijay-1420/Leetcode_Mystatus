class Solution:
    def pancakeSort(self, arr: list[int]) -> list[int]:
        flips=[]
        def flip(k):
            arr[:k]=arr[:k][::-1]
            flips.append(k)
        for size in range(len(arr),1,-1):
            i=arr.index(size)
            if i!=size-1:
                if i>0:
                    flip(i+1)
                flip(size)
        return flips