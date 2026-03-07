# Program 6.10: Principal Component Analysis

from numpy import array
from numpy import mean
from numpy import cov
from numpy.linalg import eig

# Define a matrix
A = array([[3, 4],
           [2, 1],
           [3, 6]])
print(A)

# Calculate the mean of each column
M = mean(A.T, axis=1)
print(M)

# Center columns by subtracting column means
C = A - M
print(C)

# Calculate covariance matrix of centered matrix
V = cov(C.T)
print(V)

# Eigen decomposition of covariance matrix
values, vectors = eig(V)
print(vectors)
print(values)

# Project data
P = vectors.T.dot(C.T)
print(P)
print(P.T)
