import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import chi2_contingency
# --- 1. Synthetic Data Generation ---
np.random.seed(42)  # for reproducibility
# Simulate user navigation data
num_users = 500
data = {
    'user_id': np.arange(num_users),
    'days_active': np.random.randint(1, 31, num_users),  # Days active in the app
    'screens_visited': np.random.randint(1, 20, num_users), # Number of screens visited
    'avg_session_duration': np.random.randint(1, 60, num_users), # Average session duration (minutes)
    'churned': np.random.choice([0, 1], num_users, p=[0.8, 0.2]) # 0: Not churned, 1: Churned
}
df = pd.DataFrame(data)
# Add some correlation between features and churn
df.loc[df['days_active'] < 5, 'churned'] = 1  # Users active for less than 5 days are more likely to churn
df.loc[df['screens_visited'] < 3, 'churned'] = 1 # Users visiting less than 3 screens are more likely to churn
df.loc[df['avg_session_duration'] < 2, 'churned'] = 1 # Users with short sessions are more likely to churn
# --- 2. Analysis ---
# Contingency table for churn vs. days active
contingency_table = pd.crosstab(df['churned'], df['days_active'] > 10) # more than 10 days active
chi2, p, dof, expected = chi2_contingency(contingency_table)
print("Chi-squared test for churn vs. days active (more than 10 days):")
print(f"Chi2: {chi2:.2f}, P-value: {p:.3f}")
# --- 3. Visualization ---
# Create a countplot of churn
plt.figure(figsize=(8, 6))
sns.countplot(x='churned', data=df)
plt.title('Churn Count')
plt.xlabel('Churned (0: No, 1: Yes)')
plt.ylabel('Count')
plt.savefig('churn_count.png')
print("Plot saved to churn_count.png")
# Create a boxplot of days active vs churn
plt.figure(figsize=(8, 6))
sns.boxplot(x='churned', y='days_active', data=df)
plt.title('Days Active vs. Churn')
plt.xlabel('Churned (0: No, 1: Yes)')
plt.ylabel('Days Active')
plt.savefig('days_active_vs_churn.png')
print("Plot saved to days_active_vs_churn.png")
#Scatter plot of average session duration vs days active, colored by churn
plt.figure(figsize=(10,6))
sns.scatterplot(x='avg_session_duration', y='days_active', hue='churned', data=df, palette=['blue','red'])
plt.title('Average Session Duration vs Days Active')
plt.xlabel('Average Session Duration (minutes)')
plt.ylabel('Days Active')
plt.savefig('session_duration_vs_days_active.png')
print("Plot saved to session_duration_vs_days_active.png")