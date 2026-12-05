import numpy as np

# Im gonna start by making a matrix maker so that you do inputs and stuff
def make2mats(i, j, k):
    A = np.zeros((i,k))
    B = np.zeros((k,j))
    for n in range(i):
        for m in range(j):
            for s in range(k):
                    if n % 2 == 1:
                        if m % 2 == 0:
                            if s % 2 == 1:
                                A[n,s] += int(round(np.sqrt(s**2 + m**2) / n))
                                B[s,m] += 0
                            else:
                                A[n,s] += 0
                                B[s,m] += int(round(np.sqrt(n**2 + s**2) / (n)))
                        else:
                            if s % 2 == 0:
                                A[n,s] += 0
                                B[s,m] += int(round((n + s) / (m + 1)))
                            else:
                                A[n,s] += int(round((n + s) / (m + 1)))
                                B[s,m] += 0
                    else:
                        if m % 2 == 1:
                            if s % 2 == 0:
                                A[n,s] += int(round(np.sqrt(n**2 + s**2) / m))
                                B[s,m] += 0
                            else:
                                A[n,s] += 0
                                B[s,m] += int(round(np.sqrt(s**2 + m**2) / m))
                        else:
                            if s % 2 == 1:
                                A[n,s] += 0
                                B[s,m] += int(round((n + m) / (s + 1)))
                            else:
                                A[n,s] += int(round((n + m) / (s + 1)))
                                B[s,m] += 0
    print(f"Matrix A = \n{A}")
    print(f"Matrix B = \n{B}")
    return A, B

def thlmm(A, B):
    n, s = A.shape # chose "s" as short hand for shared
    s2, m = B.shape
    C = np.zeros((n,m))
    for i in range(n):
        for j in range(m):
            for k in range(s):
                C[i,j] += int(A[i,k] * B[k, j])
    print(f"Using three loops, A x B = Matrix C:\n{C}")
    return C

def twlmm(A, B):
    # just editing the thlmm to fit the new req's
    n, s = A.shape
    s2, m = B.shape
    C = np.zeros((n,m))
    for i in range(n):
        for j in range(m):
            C[i,j] += int(A[i,:] @ B[:, j])
    print(f"Using two loops, A x B = Matrix C:\n{C}")
    return C 

def lmm(A, B):
    # semi edit of the last two but more of an entire overhaul
    n = len(A)
    s = len(A[0])
    m = len(B[0])
    C = [[0 for _ in range(m)] for _ in range (n)]
    for i in range(n):
        for j in range(m):
            for k in range(s):
                C[i][j] += int(A[i][k] * B[k][j])
    print(f"Using lists, A x B = Matrix C:\n{C}")
    return C

i = int(input("Matrix A's row amount:\n"))
j = int(input("Matrix B's Column amount:\n"))
k = int(input("The amount value that is common between the matrices:\n"))

A, B = make2mats(i, j, k)
thlmm(A, B)
twlmm(A, B)
lmm(A, B)