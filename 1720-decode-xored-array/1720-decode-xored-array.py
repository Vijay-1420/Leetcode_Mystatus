class Solution:
    def decode(self, encoded: list[int], first: int) -> list[int]:
        ans=[first]

        for num in encoded:
            ans.append(ans[-1]^num)
        return ans
        