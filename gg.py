import pandas as pd
df=pd.read_csv('dirtydata.csv')
x=df.mean()
df.fillna(x,inplace=True)
print(df)