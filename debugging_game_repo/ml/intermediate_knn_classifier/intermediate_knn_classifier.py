# DIFFICULTY: INTERMEDIATE
# STATUS: CLEAN

import numpy as np

def knn_classifier(X_train, y_train, X_test, k=3):
    """K-nearest neighbors classifier implementation."""
    predictions = []

    for test_point in X_test:
        distances = []
        for i, train_point in enumerate(X_train):
            dist = np.sqrt(np.sum((test_point - train_point) ** 2))
            distances.append((dist, y_train[i]))

        distances.sort()
        neighbors = distances[:k]
        prediction = max(set([label for _, label in neighbors]),
                        key=[label for _, label in neighbors].count)
        predictions.append(prediction)

    return predictions

# Test data
X_train = [[1, 2], [2, 3], [3, 1], [6, 5], [7, 7], [8, 6]]
y_train = [0, 0, 0, 1, 1, 1]
X_test = [[2, 2], [7, 6]]
print(f"Predictions: {knn_classifier(X_train, y_train, X_test)}")