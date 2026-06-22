import numpy as np

# Linear Regression using Gradient Descent
X = np.array([1,2,3,4,5])
y = np.array([2,4,6,8,10])

m = 0
b = 0
lr = 0.01

for i in range(1000):
    y_pred = m * X + b

    dm = (-2/len(X)) * np.sum(X * (y - y_pred))
    db = (-2/len(X)) * np.sum(y - y_pred)

    m -= lr * dm
    b -= lr * db

print("Slope:", m)
print("Intercept:", b)