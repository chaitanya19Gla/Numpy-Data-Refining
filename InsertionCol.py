import pandas as pd
from pathlib import Path

data = {
    'Name':["Sandy","Ganddhi","Manddi","Randy"],
    'Ages':[20,100,40,50],
    'Salaries':[200000,1000,300000,4000000]
}
df = pd.DataFrame(data)
# print(df)
#this below statement will change the actual salries 
# df['Salaries'] = df['Salaries']*0.1 + df['Salaries']
#To add a column to show how much the bonus is actual given by the company 
# df['Bonus'] = df['Salaries']*0.1
# print(df)
#USING THE INSERT METHOD OF PANDAS 
df.insert(0 , "Bonus" ,df['Salaries']*0.1)
print(df)