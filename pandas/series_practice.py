import pandas as pd

#pd.Series(data)---> data can be list/tuple/dict

data = [1,2,3,4,5,6]

series_1 = pd.Series(data)

print(series_1)

#creating series using dictionary

data={"a":20,"b":30,"c":40,"d":50,"e":60,"f":70,"g":80,"h":90}

result = pd.Series(data)

print(result)

#methods-----

print(result.ndim)

print(result.index)

print(result.shape)

print(result.dtype)

print(result.head(3))# by default it is 5 here we explicitily give 3

print(result.tail())# by default it is 5

print(result.tail(3))

s1 = pd.Series([12,2,2,3,4,5,6])

s2 = pd.Series([4,9,12,13,15,6,2])

print(s1.add(s2))

print(s1.subtract(s2))

print(s1.multiply(s2))

print(s1.divide(s2))

print(pd.concat([s1,s2]))

