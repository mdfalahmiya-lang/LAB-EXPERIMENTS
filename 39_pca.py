# Dimensionality Reduction using PCA
# To reduce the number of features of a data set using Principal Component Analysis (PCA).

from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

if __name__ == "__main__":
    iris = load_iris()
    X = StandardScaler().fit_transform(iris.data)
    pca = PCA(n_components=2)
    Z = pca.fit_transform(X)

    print('Original shape :', X.shape)
    print('Reduced shape  :', Z.shape)
    print('Explained variance ratio:', pca.explained_variance_ratio_.round(4))
    print('Total variance retained :', round(pca.explained_variance_ratio_.sum(), 4))
    print("First 5 transformed samples:\n", Z[:5].round(4))
