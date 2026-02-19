import pandas as pd

name={
    'frist_name':["Jaypal","Vikas","Shailesh","Pramod"],
    'last_name':["Tupare","Kambale","Shinde","Kumbhar"]
}

total_name=pd.concat(['frist_name' + 'last_name'])
print(total_name)