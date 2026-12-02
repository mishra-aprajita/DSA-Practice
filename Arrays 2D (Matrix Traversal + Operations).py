
def solution(matrix: list) -> str:
    if not matrix or not matrix[0]:
        return "[]\n[]\n0"

    r = len(matrix)
    c = len(matrix[0])

    row = []
    for i in range(r):
        for j in range(c):
            row.append(str(matrix[i][j]))

    col = []
    for j in range(c):
        for i in range(r):
            col.append(str(matrix[i][j]))

    total_sum = sum(sum(x) for x in matrix)

    return "[" + ", ".join(row) + "]\n" + \
           "[" + ", ".join(col) + "]\n" + str(total_sum)
