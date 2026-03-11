import numpy as np

def qr_decomposition(A):
    A = np.array(A, dtype=float)
    m, n = A.shape
    Q = np.zeros((m, n))
    R = np.zeros((n, n))
    for j in range(n):
        v = A[:, j]
        for i in range(j):
            R[i, j] = np.dot(Q[:, i], A[:, j])
            v = v - R[i, j] * Q[:, i]
        R[j, j] = np.linalg.norm(v)
        Q[:, j] = v / R[j, j]
    return Q, R

m = int(input("Enter number of rows: "))
n = int(input("Enter number of columns: "))

A = []
for i in range(m):
    while True:
        row = list(map(float, input(f"Enter row {i+1} values separated by space: ").split()))
        if len(row) == n:
            A.append(row)
            break
        else:
            print("Row must contain exactly", n, "values. Try again.")

Q, R = qr_decomposition(A)

print("Q:")
print(Q)
print("R:")
print(R)



