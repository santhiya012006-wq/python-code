import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("ThisPC/Documents/python/student_detail")

X = data[['study_hours', 'attendance', 'internal_marks']]
y = data['result']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# ANN model
model = MLPClassifier(hidden_layer_sizes=(5,), max_iter=1000)

# Train model
model.fit(X_train, y_train)

# Test model
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# New student prediction
new_student = [[4, 65, 55]]
result = model.predict(new_student)

if result[0] == 1:
    print("Prediction: PASS")
else:
    print("Prediction: FAIL")
