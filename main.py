import pandas as pd

# 1. Series and DataFrame
print(pd.Series([10, 20, 30], index=["a", "b", "c"]))
df = pd.DataFrame({
    "name": ["Anna", "Ivan", "Olga", "Pavel", "Maria", "Oleg", "Irina"],
    "department": ["IT", "IT", "HR", "HR", "Sales", "Sales", "Legal"],
    "salary": [85000, None, 65000, 73000, 90000, 74000, None],
    "bonus": [5000, None, 2000, None, 10000, 3000, None],
    "hire_date": pd.date_range("2021-01-01", periods=7),
})
print(df.head(), df.tail(), sep="\n")
df.info()
print(df.describe())

# 2. Indexing and filtering
print(df.loc[df["department"].eq("IT"), ["name", "salary"]])
print(df.iloc[:3, :2])
print(df.loc[df["salary"].gt(70000)])
df["total_comp"] = df["salary"] + df["bonus"].fillna(0)
df = df.drop(columns="hire_date")

# 3. Missing values
print(df.isna().sum())
df["salary"] = df["salary"].fillna(df.groupby("department")["salary"].transform("mean"))
df["bonus"] = df["bonus"].fillna(0)
df = df.dropna(subset=["salary"]).copy()
df["total_comp"] = df["salary"] + df["bonus"]

# 4. Aggregation
groups = df.groupby("department")
means = groups["salary"].mean()
print(means)
print(groups.agg(mean_salary=("salary", "mean"), max_bonus=("bonus", "max"),
                 employees=("name", "size")))
print(df.pivot_table(index="department", values="salary", aggfunc="mean"))
print(means.sort_values(ascending=False))

# 5. Merge and concat
managers = pd.DataFrame({"department": ["IT", "HR", "Sales"],
                         "manager": ["Nina", "Elena", "Boris"]})
df = df.merge(managers, on="department", how="left")
new_employee = pd.DataFrame([{"name": "Denis", "department": "IT", "salary": 80000,
                              "bonus": 4000, "total_comp": 84000, "manager": "Nina"}])
df = pd.concat([df, new_employee]).reset_index(drop=True)
print(df)

# 6. Summary
print(df.nlargest(3, "total_comp")[["name", "total_comp"]])
print(df.groupby("department")[["salary", "bonus"]].mean())
print(df["salary"].gt(75000).groupby(df["department"]).mean().rename("share_above_75000"))
