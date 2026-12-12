class Solution(object):
    def setZeroes(self, matrix):
        rows = len(matrix)
        if rows == 0:
            return
        cols = len(matrix[0])
        zerorows = [False] * rows
        zerocols = [False] * cols
        for row in range(rows):
            for col in range(cols):
                if matrix[row][col] == 0:
                    zerorows[row] = True
                    zerocols[col] = True
        

        for row in range(rows):
            for col in range(cols):
                if zerorows[row] or zerocols[col]:
                    matrix[row][col] = 0
                
        