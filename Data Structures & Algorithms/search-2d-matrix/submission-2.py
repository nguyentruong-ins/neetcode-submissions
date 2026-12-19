class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """
            1  2  4  8
            10 11 12 13
            14 20 30 40
        """
        for i in range(len(matrix)):
            if matrix[i][0] <= target and (i == len(matrix) - 1 or matrix[i + 1][0] > target):
                l, r = 0, len(matrix[i]) - 1
                while (l <= r):
                    mid = (l + r) // 2
                    if matrix[i][mid] == target:
                        return True
                    elif matrix[i][mid] < target:
                        l = mid + 1
                    else:
                        r = mid - 1
        
        return False