# Decision Tree
# To build a decision tree classifier that predicts the species of an iris flower from its measurements.

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score

if __name__ == "__main__":
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.3, random_state=42)
    model = DecisionTreeClassifier(criterion='entropy', max_depth=3, random_state=42)
    model.fit(X_train, y_train)

    print('Accuracy:', round(accuracy_score(y_test, model.predict(X_test)), 4))
    print("\nLearned tree:")
    print(export_text(model, feature_names=list(iris.feature_names)))
    sample = [[5.1, 3.5, 1.4, 0.2]]
    print('Prediction for', sample[0], '->', iris.target_names[model.predict(sample)[0]])
