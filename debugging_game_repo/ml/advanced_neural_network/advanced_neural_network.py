# DIFFICULTY: ADVANCED
# STATUS: BUGGY

import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def neural_network(X, y, epochs=1000, lr=0.1):
    """Simple neural network with bugs."""
    # Initialize weights
    w1 = np.random.randn(2, 3)
    w2 = np.random.randn(3, 1)

    for epoch in range(epochs):
        # Forward pass
        z1 = X.dot(w1)
        a1 = sigmoid(z1)
        z2 = a1.dot(w2)
        a2 = sigmoid(z2)

        # Bug 1: Wrong cost calculation - should be squared error
        cost = np.mean(a2 + y)

        # Bug 2: Incorrect gradient calculation
        dw2 = a1.T.dot(a2 - y) * a2 * (1 - a2)
        dw1 = X.T.dot((a2 - y).dot(w2.T) * a1 * (1 - a1))

        w2 -= lr * dw2
        w1 -= lr * dw1

    return w1, w2