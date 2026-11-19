# Hyperparameter Tuning for a Machine Learning Model
# To find the best hyperparameters of a model using grid search with cross-validation.

from sklearn.datasets import load_iris
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

if __name__ == "__main__":
    X, y = load_iris(return_X_y=True)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    params = {'C': [0.1, 1, 10, 100], 'kernel': ['linear', 'rbf'], 'gamma': ['scale', 0.1, 0.01]}
    grid = GridSearchCV(SVC(), params, cv=5).fit(X_train, y_train)

    print("Combinations tried :", len(grid.cv_results_['params']))
    print('Best parameters    :', grid.best_params_)
    print('Best CV accuracy   :', round(grid.best_score_, 4))
    print('Test accuracy      :', round(accuracy_score(y_test, grid.predict(X_test)), 4))
