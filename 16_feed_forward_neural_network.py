# Feed Forward Neural Network
# To implement a feed-forward neural network trained with backpropagation so that it learns the XOR function.

import numpy as np

if __name__ == "__main__":
    np.random.seed(1)
    X = np.array([[0,0],[0,1],[1,0],[1,1]])
    y = np.array([[0],[1],[1],[0]])
    sigmoid = lambda z: 1 / (1 + np.exp(-z))

    W1 = np.random.randn(2, 4); b1 = np.zeros((1, 4))
    W2 = np.random.randn(4, 1); b2 = np.zeros((1, 1))
    lr = 0.5

    for epoch in range(10001):
        h = sigmoid(X @ W1 + b1)          # forward pass
        out = sigmoid(h @ W2 + b2)
        loss = np.mean((y - out) ** 2)
        d_out = (out - y) * out * (1 - out)   # backpropagation
        d_h = d_out @ W2.T * h * (1 - h)
        W2 -= lr * h.T @ d_out; b2 -= lr * d_out.sum(0, keepdims=True)
        W1 -= lr * X.T @ d_h;   b1 -= lr * d_h.sum(0, keepdims=True)
        if epoch % 2000 == 0:
            print(f'Epoch {epoch:5d}  Loss = {loss:.6f}')

    print("\nInput -> Predicted (rounded)")
    for xi, p in zip(X, out):
        print(xi, '->', round(float(p[0]), 4), '->', int(p[0] > 0.5))
