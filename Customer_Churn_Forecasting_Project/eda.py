
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("dataset.csv")

sns.countplot(x="churn", data=df)
plt.title("Churn Distribution")
plt.show()

sns.boxplot(x="churn", y="monthly_charges", data=df)
plt.title("Monthly Charges vs Churn")
plt.show()

sns.boxplot(x="churn", y="tenure_months", data=df)
plt.title("Tenure vs Churn")
plt.show()
