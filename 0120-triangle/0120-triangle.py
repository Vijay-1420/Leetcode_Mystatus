class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)

        i = n - 2

        while i >= 0:
            j = 0

            while j < len(triangle[i]):
                triangle[i][j] += min(triangle[i+1][j],
                                      triangle[i+1][j+1])
                j += 1

            i -= 1

        return triangle[0][0]
