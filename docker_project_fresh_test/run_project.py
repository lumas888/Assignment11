import joblib
import pandas as pd
from sklearn.metrics import confusion_matrix

model = joblib.load('model.joblib')
test = pd.read_csv('test.csv')

X_test = test.drop(columns='label')
y_test = test['label']
y_pred = model.predict(X_test)

cm = confusion_matrix(y_test, y_pred, labels=model.classes_)
print('Confusion matrix (rows = actual, columns = predicted):')
print(pd.DataFrame(cm, index=['Actual 0', 'Actual 1'], columns=['Predicted 0', 'Predicted 1']))
