# Neural Network for Image Classification
# To classify images of handwritten digits using a multi-layer neural network.

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

if __name__ == "__main__":
    digits = load_digits()                     # 8x8 grey-scale images of digits 0-9
    X_train, X_test, y_train, y_test = train_test_split(digits.data, digits.target, test_size=0.2, random_state=42)
    sc = StandardScaler().fit(X_train)
    X_train, X_test = sc.transform(X_train), sc.transform(X_test)

    net = MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=300, random_state=42)
    net.fit(X_train, y_train)

    print('Training accuracy:', round(net.score(X_train, y_train), 4))
    print('Test accuracy    :', round(accuracy_score(y_test, net.predict(X_test)), 4))
    print('Actual   :', y_test[:10].tolist())
    print('Predicted:', net.predict(X_test[:10]).tolist())
