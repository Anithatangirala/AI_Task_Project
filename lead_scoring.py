# lead_scoring.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Load data
data = pd.read_csv('Data/sample_leads.csv')  # note: 'Data' with capital D

# Encode CompanySize manually (Small/Medium/Large -> 0/1/2)
size_mapping = {'Small': 0, 'Medium': 1, 'Large': 2}
data['CompanySize'] = data['CompanySize'].map(size_mapping)

# Separate label encoders for each categorical column
industry_le = LabelEncoder()
leadsource_le = LabelEncoder()

data['Industry'] = industry_le.fit_transform(data['Industry'])
data['LeadSource'] = leadsource_le.fit_transform(data['LeadSource'])

# Features and target
X = data[['CompanySize', 'Industry', 'AnnualRevenue', 'NumEmployees', 'LeadSource']]
y = data['Converted']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression(max_iter=1000, solver="liblinear")
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))

# Example: Score a new lead
new_lead = pd.DataFrame({
    'CompanySize': [size_mapping['Medium']],          # Medium
    'Industry': [industry_le.transform(['Tech'])[0]],
    'AnnualRevenue': [180000],
    'NumEmployees': [20],
    'LeadSource': [leadsource_le.transform(['Referral'])[0]]
})

score = model.predict_proba(new_lead)[0][1]  # Probability of conversion
print(f"Lead Conversion Probability: {score:.2f}")