import pandas as pd 

data={
    "names":["akhil","meera","rahul","arun"],
    "age":[25,28,30,31],
    "dept":["it","hr","testing","hr"],
    "salary":[10000,20000,17000,25000]
}

result = pd.DataFrame(data)
print(result)

print(result.head(2))

print(result.tail(2))

print(result.shape)

print(result.columns)

result.columns = ["Names","Age","Dept","Salary"]

print(result)

result["place"] =["kochi","tvm","idk","thrissur"]
print(result)

print(result.describe())#----> returns the statistical summary of the dataframe columns contains the numerical values

print(result['place'])
print(result['Age'])
print(result.sort_values(by="Age"))  # in ascending order
print(result.sort_values(by="Age",ascending=False))  # in descending order

print(result.columns)  #(['Names', 'Age', 'Dept', 'Salary', 'place'], dtype='str')

print(result.sample())   # Names  Age Dept  Salary place
                      # 1  meera   28   hr   20000   tvm

print(result.dtypes)






