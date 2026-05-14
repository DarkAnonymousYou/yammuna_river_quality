import os
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, roc_curve, auc
from sklearn.preprocessing import label_binarize
import matplotlib.pyplot as plt
from itertools import cycle

# Setup robust paths relative to the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, 'data', 'yamuna.csv')
model_path = os.path.join(BASE_DIR, 'final_model1.pkl')
plot_path = os.path.join(BASE_DIR, 'docs', 'rf_roc_curve_multiclass.png')

# Load Data
data = pd.read_csv(data_path)

X = data.drop('grade', axis=1) # Inputs data  
Y = data['grade']   # Outputs data 

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, shuffle=True, random_state=1)

# Train Model
classifier = RandomForestClassifier(n_estimators=10, criterion='gini')
classifier.fit(X_train, Y_train)
Y_predict = classifier.predict(X_test)

# Evaluation
print("Accuracy Score:-", accuracy_score(Y_test, Y_predict) * 100)
print("\nConfusion Matrix:\n", confusion_matrix(Y_test, Y_predict))
print("\nClassification Report:\n", classification_report(Y_test, Y_predict, zero_division=0))

# ROC Curve and AUC Plot
classes = classifier.classes_
Y_test_bin = label_binarize(Y_test, classes=classes)
n_classes = len(classes)
Y_predict_prob = classifier.predict_proba(X_test)

fpr = dict()
tpr = dict()
roc_auc = dict()

for i in range(n_classes):
    fpr[i], tpr[i], _ = roc_curve(Y_test_bin[:, i], Y_predict_prob[:, i])
    roc_auc[i] = auc(fpr[i], tpr[i])

fpr["micro"], tpr["micro"], _ = roc_curve(Y_test_bin.ravel(), Y_predict_prob.ravel())
roc_auc["micro"] = auc(fpr["micro"], tpr["micro"])

plt.figure(figsize=(10, 8))
plt.plot(fpr["micro"], tpr["micro"],
         label=f'micro-average ROC curve (area = {roc_auc["micro"]:0.2f})',
         color='deeppink', linestyle=':', linewidth=4)

colors = cycle(['aqua', 'darkorange', 'cornflowerblue'])
for i, color in zip(range(n_classes), colors):
    plt.plot(fpr[i], tpr[i], color=color, lw=2,
             label=f'ROC curve of Grade {classes[i]} (area = {roc_auc[i]:0.2f})')

plt.plot([0, 1], [0, 1], 'k--', lw=2)
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Multi-class ROC Curve for Random Forest Model')
plt.legend(loc="lower right")
plt.grid(True, alpha=0.3)

# Save Plot
plt.savefig(plot_path)
print(f"\nROC Curve saved successfully to {plot_path}")

# Save Model
pickle.dump(classifier, open(model_path, 'wb'))
print(f"\nModel saved successfully to {model_path}")