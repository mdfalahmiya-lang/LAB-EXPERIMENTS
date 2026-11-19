# K-Means Clustering
# To group similar data points into clusters using the k-means algorithm.

import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

if __name__ == "__main__":
    X, true_labels = make_blobs(n_samples=300, centers=3, cluster_std=0.8, random_state=7)
    km = KMeans(n_clusters=3, n_init=10, random_state=7).fit(X)

    print("Cluster centres:\n", km.cluster_centers_.round(3))
    print('Points per cluster:', np.bincount(km.labels_).tolist())
    print('Inertia (WCSS)    :', round(km.inertia_, 3))
    print('Silhouette score  :', round(silhouette_score(X, km.labels_), 4))
    print('New point [0, 0] belongs to cluster', km.predict([[0, 0]])[0])
    print("\nElbow method (inertia vs k):")
    for k in range(1, 7):
        print(f'  k = {k}: {KMeans(n_clusters=k, n_init=10, random_state=7).fit(X).inertia_:.2f}')
