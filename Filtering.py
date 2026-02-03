import pandas as pd
from pathlib import Path

#SELF CREATED DATA FRAME AND THEN FILTERING________________________________________________
data = {
    'Name':["Sandy","Ganddhi","Manddi","Randy"],
    'Ages':[20,100,40,50],
    'Salaries':[200000,1000,300000,4000000]
}
dd = pd.DataFrame(data)
Sal = dd[dd['Salaries']>20000]
# print(dd)
# print(Sal)
#____________________________________________________________________________________________
#THIS FILE IS CSV AND FILTER 
Path = r'C:\Users\2474971\OneDrive - Cognizant\Desktop\Python ke sath khilwaad\Pandat_Ji\sales_data_sample.csv'
df = pd.read_csv(Path,encoding="cp1252")
deal = df[df['QUANTITYORDERED']>30]
multiple_coonditions = df[(df['QUANTITYORDERED']>30) & (df['DEALSIZE']=='Small')]
# print(deal)
print(multiple_coonditions)