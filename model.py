from sklearn.linear_model import LogisticRegression
import numpy as np

model = LogisticRegression()

# dummy training data
X = np.array([
    [50000, 700], [20000, 500], [80000, 750], [30000, 600]
])
y = [1, 0, 1, 0]

model.fit(X, y)

def predict(data):
    return model.predict([data])[0]