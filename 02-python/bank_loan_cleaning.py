import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import mysql.connector

train=pd.read_csv("C:/Users/shukl_wmeshqg/OneDrive/Desktop/bank_loan_train.csv")
test=pd.read_csv("C:/Users/shukl_wmeshqg/OneDrive/Desktop/bank_loan_test.csv")


# DATA INSPECTION
print("SHAPE OF DATA FILES:\n")
print(train.shape,"\n")
print(test.shape,"\n")

print("DATA DESCRIBE:\n")
print(test.describe(),"\n")
print(train.describe(),"\n")

print("Data info:\n")
print(test.info(),"\n")
print(train.info(),"\n")

print("Null value count in test data:\n")
print(test.isnull().sum(),"\n")
print("Null value count in train data:\n")
print(train.isnull().sum(),"\n")

print("Datatypes of data coloum:\n")
print(test.dtypes,"\n")
print(train.dtypes,"\n")

print("Duplicates:\n")
print(test.duplicated().sum())
print(train.duplicated().sum())

print(test.duplicated(),"\n")
print(train.duplicated(),"\n")




# DUPLICATES REMOVAL
print("Length before duplicates are removed:\n")
print(len(train),"\n")
train=train.drop_duplicates()
print("Length after the duplicates are removed:\n")
print(len(train),"\n")



# MISSING VALUE HANDLEING FOR TEST FILE 

test['Credit Score']=test["Credit Score"].fillna(test["Credit Score"].median())
test['Annual Income']=test['Annual Income'].fillna(test["Annual Income"].median())
test['Years in current job']=test["Years in current job"].fillna(test["Years in current job"].mode()[0])
test['Months since last delinquent']=test["Months since last delinquent"].fillna(0)
test['Bankruptcies']=test['Bankruptcies'].fillna(0)
test['Tax Liens']= test['Tax Liens'].fillna(0)

print(test.isnull().sum())


# MISSING VALUE HANDLEING IN THE TRAIN FILE

train['Credit Score']=train['Credit Score'].fillna(train['Credit Score'].median())
train['Annual Income']=train['Annual Income'].fillna(train["Annual Income"].median())
train['Years in current job']=train['Years in current job'].fillna(train['Years in current job'].mode()[0])
train['Months since last delinquent']=train['Months since last delinquent'].fillna(0)
train['Maximum Open Credit']=train['Maximum Open Credit'].fillna(train['Maximum Open Credit'].median())
train['Bankruptcies']=train['Bankruptcies'].fillna(0)
train['Tax Liens']= train['Tax Liens'].fillna(0)

print(train.isnull().sum())

# DATA TYPES CONVERSION

test['Credit Score']=test['Credit Score'].astype(int)
test['Bankruptcies']=test ["Bankruptcies"].astype(int)
test["Tax Liens"]=test['Tax Liens'].astype(int)
test['Months since last delinquent']=test['Months since last delinquent'].astype(int)

train['Credit Score']=train['Credit Score'].astype(int)
train['Bankruptcies']=train["Bankruptcies"].astype(int)
train["Tax Liens"]=train['Tax Liens'].astype(int)
train['Months since last delinquent']=train['Months since last delinquent'].astype(int)


# STRING CLEANING

test['Term']=test['Term'].str.strip().str.lower()
test['Years in current job']=test['Years in current job'].str.strip().str.lower()
test['Home Ownership']=test['Home Ownership'].str.strip().str.lower()
test['Purpose']=test['Purpose'].str.strip().str.lower()

train['Term']=train['Term'].str.strip().str.lower()
train ['Years in current job']=train['Years in current job'].str.strip().str.lower()
train['Home Ownership']=train['Home Ownership'].str.strip().str.lower()
train ['Purpose']=train['Purpose'].str.strip().str.lower()
train ['Loan Status']=train['Loan Status'].str.strip().str.lower()

# OUTLIERS HANDLEING 

print("MAX CREDIT SCORE:",test['Credit Score'].max())
print("MIN CREDIT SCORE:",test['Credit Score'].min())
print((test['Credit Score'] > 850).sum())
print(test[test['Credit Score'] > 850]['Credit Score'].head(20))
test.loc[test['Credit Score']>850,"Credit Score"]=test.loc[test['Credit Score']>850,"Credit Score"]/10
print("new max credit score",test['Credit Score'].max())
print("new min credit score",test['Credit Score'].min())

# CREDIT SCORE OUTLIER HANDLING
print("MAX CREDIT SCORE:",train['Credit Score'].max())
print("MIN CREDIT SCORE:",train['Credit Score'].min())
print((train['Credit Score'] > 850).sum())
print(train[train['Credit Score'] > 850]['Credit Score'].head(20))
train.loc[train['Credit Score']>850,"Credit Score"]=train.loc[train['Credit Score']>850,"Credit Score"]/10
print("new max credit score",train['Credit Score'].max())
print("new min credit score",train['Credit Score'].min())

# CURRENT LOAN AMOUNT OUTLIER HANDLEING

print("MAX Current Loan Amount:", test['Current Loan Amount'].max())
print("MIN Current Loan Amount:", test['Current Loan Amount'].min())
test['Current Loan Amount'] = test['Current Loan Amount'].replace(99999999, np.nan)
test['Current Loan Amount'] = test['Current Loan Amount'].fillna(test['Current Loan Amount'].median())
print("new max loan amount",test['Current Loan Amount'].max())
print("new min loan amount",test['Current Loan Amount'].min())

print("MAX Current Loan Amount:", train['Current Loan Amount'].max())
print("MIN Current Loan Amount:", train['Current Loan Amount'].min())
train['Current Loan Amount'] = train['Current Loan Amount'].replace(99999999, np.nan)
train['Current Loan Amount'] = train['Current Loan Amount'].fillna(train['Current Loan Amount'].median())
print("new max loan amount",train['Current Loan Amount'].max())
print("new min loan amount",train['Current Loan Amount'].min())

# LOAN STATUS FLAG COLUM CREATION
train['Loan_Status_flag']=train['Loan Status'].map({
    "fully paid":1,
    "charged off":0
})

# GOOD LOAN PERCENTAGE VS BAD LOAN PERCENTAGE

print(train[['Loan Status', 'Loan_Status_flag']].head(10))
print(train['Loan_Status_flag'].value_counts())
total=train["Loan_Status_flag"].count()
good_loan=67146
bad_loan=22639

good_loan_percentage=round(good_loan/total *100,2)
bad_loan_percentage=round(bad_loan/total*100,2)

print ('GOOD LOAN PERCENTAGE:',good_loan_percentage )
print('BAD LOAN PERCENTAGE:',bad_loan_percentage)

test.columns=(test.columns.str.strip().str.lower().str.replace(" ","_"))
train.columns=(train.columns.str.strip().str.lower().str.replace(" ","_"))
from sqlalchemy import create_engine
engine=create_engine("mysql+pymysql://root:2006@localhost/bank")
test.to_sql(name="test",if_exists="replace",con=engine,index="false")
train.to_sql(name="train",if_exists="replace",con=engine,index="false")


print("TEST AND TRAIN TABLE ARE SUCCESSFULLY STORED IN MYSQL BANK DATA BASE")
