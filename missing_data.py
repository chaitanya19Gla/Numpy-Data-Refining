import pandas as pd

data = {
    'Name':["Sandy","Ganddhi","Manddi","Randy",None],
    'Ages':[20,100,40,50,None],
    'Salaries':[200000,1000,300000,4000000,None]
}
df = pd.DataFrame(data)
print(df.isnull().sum())