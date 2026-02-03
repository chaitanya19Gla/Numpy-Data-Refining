import pandas as pd
from pathlib import Path
data = {
    'Name':["Sandy","Ganddhi","Manddi","Randy"],
    'Ages':[20,100,40,50],
    'Salaries':[200000,1000,300000,4000000]
}
df = pd.DataFrame(data)

df.drop(columns=['Ages'],inplace=True)
print(df)