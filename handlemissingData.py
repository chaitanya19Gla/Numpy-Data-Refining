import pandas as pd

data = {
    'Name':["Sandy","Ganddhi","Manddi","Randy",None],
    'Ages':[20,100,40,50,None],
    'Salaries':[200000,1000,300000,4000000,None]
}
df = pd.DataFrame(data)
#df.dropna(inplace=True)
print(df)
#Fill no avaibke value MEan, mode vlaues
df.fillna(0 ,inplace=True)
print(df)
