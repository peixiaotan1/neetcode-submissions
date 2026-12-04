class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowlen = len(matrix[0])
        l = 0
        r =  rowlen * len(matrix) - 1
        m = 0
        while l <= r:
            mid = l+(r-l) // 2
            col = mid % rowlen
            row = mid // rowlen

            if target == matrix[row][col]: return True

            if matrix[row][col] > target:
                r = mid-1
            else:
                l = mid+1
        return False