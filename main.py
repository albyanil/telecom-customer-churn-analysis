import pandas as pd



# ======================
# LOAD DATASET
# ======================

df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# ======================
# DATA INSPECTION
# ======================

print(df.head())
print(df.shape)
print(df.info())

# ======================
# MISSING VALUES
# ======================

print(df.isnull().sum())

# ======================
# CHURN ANALYSIS
# ======================

print(df["Churn"].value_counts())

# ======================
# CONTRACT ANALYSIS
# ======================


pd.crosstab(df["gender"], df["Churn"])


pd.crosstab(df["Contract"], df["Churn"])

pd.crosstab(df["SeniorCitizen"], df["Churn"])

pd.crosstab(
    df["PaymentMethod"],
    df["Churn"],
    normalize="index"
) * 100


pd.crosstab(df["InternetService"], df["Churn"])

df["tenure"].describe()

df["MonthlyCharges"].describe()

print("\n TENURE BY CHURN")
print(
    df.groupby("Churn")["tenure"].mean()
)

print("\nMONTHLY CHARGES BY CHURN")

print(
    df.groupby("Churn")["MonthlyCharges"].mean()
)

'''
VISUALIZATIONS
'''
import matplotlib.pyplot as plt

df["Churn"].value_counts().plot(kind="bar")

plt.title("Customer Churn Distribution")
plt.ylabel("Number of Customers")

plt.savefig("images/churn_distribution.png")
plt.show()

pd.crosstab(df["Contract"], df["Churn"]).plot(kind="bar")

plt.title("Contract Type vs Churn")
plt.ylabel("Number of Customers")

plt.savefig("images/contract_vs_churn.png")
plt.show()

pd.crosstab(df["InternetService"], df["Churn"]).plot(kind="bar")

plt.title("Internet Service vs Churn")
plt.ylabel("Number of Customers")

plt.savefig("images/internet_service_vs_churn.png")
plt.show()


