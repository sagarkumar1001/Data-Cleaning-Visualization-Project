import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("sales_data.csv")
print("Original shape:",df.shape)
df.columns=df.columns.str.strip()
df=df.drop_duplicates()
df["Sales"]=df["Sales"].fillna(df["Sales"].median())

Q1=df["Sales"].quantile(0.25);Q3=df["Sales"].quantile(0.75)
IQR=Q3-Q1
low=Q1-1.5*IQR; high=Q3+1.5*IQR
df=df[(df["Sales"]>=low)&(df["Sales"]<=high)]

fig,axs=plt.subplots(2,2,figsize=(10,8))
sns.barplot(data=df.groupby("Category",as_index=False)["Sales"].sum(),x="Category",y="Sales",ax=axs[0,0])
axs[0,0].set_title("Sales by Category")
df["Region"].value_counts().plot(kind="pie",autopct="%1.1f%%",ax=axs[0,1])
axs[0,1].set_ylabel("")
axs[0,1].set_title("Region Distribution")
sns.histplot(df["Sales"],bins=10,ax=axs[1,0])
axs[1,0].set_title("Sales Histogram")
sns.scatterplot(data=df,x="Sales",y="Profit",ax=axs[1,1])
axs[1,1].set_title("Sales vs Profit")
plt.tight_layout()
plt.savefig("dashboard.png")
df.to_csv("cleaned_data.csv",index=False)
print("Cleaned rows:",len(df))
print("Dashboard saved as dashboard.png")
