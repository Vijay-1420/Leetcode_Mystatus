class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        rows = len(mat)
        cols = len(mat[0])

        left = 0
        right = cols - 1

        while left <= right:

            mid = (left + right) // 2

            max_row = 0

            for i in range(rows):
                if mat[i][mid] > mat[max_row][mid]:
                    max_row = i

            current = mat[max_row][mid]

            left_val = mat[max_row][mid - 1] if mid > 0 else -1
            right_val = mat[max_row][mid + 1] if mid < cols - 1 else -1

            if current > left_val and current > right_val:
                return [max_row, mid]

            elif right_val > current:
                left = mid + 1

            else:
                right = mid - 1