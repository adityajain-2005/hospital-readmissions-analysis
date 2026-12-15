import pandas as pd
df=pd.read_csv(r"hospital_readmissions_raw (2).csv")


# print(df.columns)
# print(df[df["admission_id"].duplicated(keep=False)].sort_values("admission_id"))
df=df.drop_duplicates()
# print(df.shape)

df["age"]=pd.to_numeric(df["age"],errors="coerce")

df["age"]=df["age"].astype("Int64")
df.loc[(df["age"]>100)|(df["age"]<0),"age"]=pd.NA
df["gender"]=df["gender"].replace(["F","M"],["Female","Male"]).str.capitalize()
df["department"]=df["department"].replace(['Ortho','Cardio','Neuro','Gen Med','Pulmo'],['Orthopedics','Cardiology','Neurology','General medicine','Pulmonology']).str.title()
# print(df["department"].unique())

df["discharge_date"]=pd.to_datetime(df["discharge_date"],format="mixed",dayfirst=True,errors="coerce")
df["admission_date"]=pd.to_datetime(df["admission_date"],format="mixed",dayfirst=True,errors="coerce")

swapped=df["admission_date"]>df["discharge_date"]
df.loc[swapped,["admission_date","discharge_date"]]=df.loc[swapped,["discharge_date","admission_date"]].values
df["length_of_stay_days"]=(df["discharge_date"]-df["admission_date"]).dt.days.clip(lower=1)

df["billing_amount"]=pd.to_numeric(df["billing_amount"].str.replace("₹","").str.replace(",",""),errors="coerce")

df["readmitted_30d"]=df["readmitted_30d"].replace(["N","0","Y","1"],["No","No","Yes","Yes"]).str.title()
for col in df.select_dtypes(include=["object","string"]).columns:
    print(f"--{col}--")
    print(df[col].isnull().sum())
    print(df[col].unique())

df.info()
# print(df.head(10))

df.to_csv("project2.csv",index=False,na_rep="")