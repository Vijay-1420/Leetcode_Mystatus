class Solution:
    def maxDepth(self, s: str) -> int:
        count=0
        maximum=0
        for ch in s:
            if ch=="(":
                count+=1
                maximum=max(maximum,count)
            elif ch==")":
                count-=1
        return maximum