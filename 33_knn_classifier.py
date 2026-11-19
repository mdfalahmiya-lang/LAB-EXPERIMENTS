# K-Nearest Neighbours Classifier
# To classify iris flowers using the k-nearest neighbours algorithm.

from collections import Counter
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

def knn_predict(x, k=3):
    dist = np.sqrt(((X_train - x) ** 2).sum(axis=1))      # Euclidean distance
    nearest = y_train[np.argsort(dist)[:k]]
    return Counter(nearest).most_common(1)[0][0]           # majority vote

if __name__ == "__main__":
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.3, random_state=42)


    preds = [knn_predict(x) for x in X_test]
    acc = np.mean(np.array(preds) == y_test)
    print('k = 3')
    print('Accuracy:', round(acc, 4))
    sample = np.array([6.0, 2.9, 4.5, 1.5])
    print('Prediction for', sample.tolist(), '->', iris.target_names[knn_predict(sample)])
