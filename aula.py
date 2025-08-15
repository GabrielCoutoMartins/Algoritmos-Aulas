import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
url='https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
base0 =pd.read_csv(url)
base1 =pd.read_csv(url, sep=',', names=['sepal.length','sepal.width','petal.length','petal.width','Especie'])
base1['sepal.length'].hist(bins=20)
base1['sepal.width'].hist(bins=20)
base1['petal.length'].hist(bins=20)
base1['petal.width'].hist(bins=20)
plt.savefig("abc.png")
plt.show()
print (base1)