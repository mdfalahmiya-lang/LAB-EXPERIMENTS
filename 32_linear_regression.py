# Linear Regression
# To predict a continuous value (salary from years of experience) using linear regression.

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

if __name__ == "__main__":
    # Experience (years) vs Salary (in thousands)
    rng = np.random.RandomState(0)
    X = rng.uniform(1, 10, 50).reshape(-1, 1)
    y = 3.5 * X.ravel() + 20 + rng.normal(0, 2, 50)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)
    model = LinearRegression().fit(X_train, y_train)
    pred = model.predict(X_test)

    print('Slope (m)     :', round(model.coef_[0], 4))
    print('Intercept (c) :', round(model.intercept_, 4))
    print('MSE           :', round(mean_squared_error(y_test, pred), 4))
    print('R2 score      :', round(r2_score(y_test, pred), 4))
    print('Predicted salary for 7.5 years experience:', round(model.predict([[7.5]])[0], 2))
