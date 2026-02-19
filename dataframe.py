import pandas as pd

info={
    'name':['Rima','Reena','Neha','Piya'],
    'passing Year':[2022,2023,2024,2021],
    'dept name':['Mech','Civil','Cs','It']
}

file=pd.DataFrame(info)
print(file)