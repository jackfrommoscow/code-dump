class Matrix:
    value = []
    length = [0, 0]
    def __init__(self, numbers):
        self.value = numbers
        self.length[0] = len(value)
        self.length[1] = len(value[1])

    def getMatrix(self):
        return self.value

    def getLength(self):
        return self.length

    def getExpandedMatrix(self):
        result = self.getMatrix()
        l = self.getLength()
        for i in range(l[0]):
            for j in range(l[1]):
                result[i].append(result[i][j])
        return result

    def getExpandedLength(self):
        l = self.getLength()
        l[1] *= 2
        return l
         
    def printMatrix(self):
        matrix = self.getMatrix()
        l = self.getLength()

        for i in range(l[0]):
            to_print = ""
            for j in range(l[1]):
                to_print = to_print + str(matrix[i][j]) + " "
            print(to_print)

    def printExpandedMatrix(self):
        matrix = self.getExpandedMatrix()
        l = self.getExpandedLength()

        for i in range(l[0]):
            to_print = ""
            for j in range(l[1]):
                to_print = to_print + str(matrix[i][j]) + " "
                if j+1 == l[1] // 2: to_print += "| "
            print(to_print)
    
def findDeterminant(matrix, n):
    if n == 1:
        return matrix[0]
    result = 0
    for i in range(n):
        tmp = matrix
        for j in range(n):
            tmp.remove(tmp[j][0])
        tmp.remove(tmp[0])
        result += (-1)**j*findDeterminant(tmp, n-1)
    return result

value = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

matrix = Matrix(value)
matrix.printMatrix()
print(findDeterminant(value, 3))
