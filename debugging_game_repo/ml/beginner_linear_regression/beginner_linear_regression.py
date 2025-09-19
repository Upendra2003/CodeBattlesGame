# DIFFICULTY: BEGINNER
# STATUS: BUGGY

import numpy as np

def linear_regression(X, y):
    """Simple linear regression implementation with bugs."""
    X = np.array(X)
    y = np.array(y)

    # Bug 1: Wrong operator - should be X.T.dot(X)
    A = X.T + X
    b = X.T.dot(y)

    # Bug 2: Missing return statement
    weights = np.linalg.solve(A, b)

# Test data
X = [[1, 2], [1, 3], [1, 4], [1, 5]]
y = [2, 4, 6, 8]
result = linear_regression(X, y)
print(f"Weights: {result}")