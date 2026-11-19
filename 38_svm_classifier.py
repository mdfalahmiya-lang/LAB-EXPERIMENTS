# Support Vector Machine for Binary Classification
# To classify tumours as malignant or benign using a Support Vector Machine (SVM).

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

if __name__ == "__main__":
    data = load_breast_cancer()                  # binary: malignant (0) / benign (1)
    X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.3, random_state=42)
    sc = StandardScaler().fit(X_train)
    svm = SVC(kernel='rbf', C=1.0).fit(sc.transform(X_train), y_train)
    pred = svm.predict(sc.transform(X_test))

    print('Accuracy:', round(accuracy_score(y_test, pred), 4))
    print("Confusion matrix:\n", confusion_matrix(y_test, pred))
    print(classification_report(y_test, pred, target_names=data.target_names))
