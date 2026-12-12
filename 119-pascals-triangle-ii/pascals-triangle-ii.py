class Solution(object):
    def getRow(self, rowIndex):
        rowlist = [0] * (rowIndex + 1)
        rowlist[0] = 1

        for level in range(1, rowIndex + 1):
            for col in range(level, 0, -1):
                rowlist[col] = rowlist[col] + rowlist[col - 1]

        return rowlist