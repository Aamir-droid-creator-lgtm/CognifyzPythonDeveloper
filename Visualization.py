import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Load dataset(Iris dataset)
from sklearn.datasets import load_iris
iris = load_iris()

#Create a dataframe
df = pd.DataFrame(iris.data, columns = iris.feature_names)
df['species'] = iris.target_names[iris.target]

#Display sample data
print("Sample data:")
print(df.head())

#Create a pairplot using seaborn
sns.pairplot(df, hue="species")
plt.suptitle("Iris dataset - Pair plot", y = 1.02)
plt.show()
