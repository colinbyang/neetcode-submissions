class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l , r = 0, len(matrix) - 1
        while l <= r:
            m = (l + r) // 2
            if matrix[m][0] > target:
                    r = m - 1
            elif matrix[m][-1] < target:
                    l = m + 1
            else:
                left, right = 0 , len(matrix[m]) - 1
                while left <= right:
                    middle = (left + right) // 2
                    if matrix[m][middle] > target:
                        right = middle - 1
                    elif matrix[m][middle] < target:
                        left = middle + 1
                    else:
                        return True

                return False
        return False