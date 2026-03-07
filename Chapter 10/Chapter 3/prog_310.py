#Program 3.10: Designing a Box Plot of Varying Shades of Colors
import seaborn as sns
#load the iris dataset
df = sns.load_dataset('iris')
# Use a color palette to plot the box plot
sns.boxplot( x=df["species"], y=df["sepal_length"], palette="Blues")

#Program 3.11 : Designing a Box Plot of Different Colors
import seaborn as sns
#load the iris dataset
df = sns.load_dataset('iris')
# Use a color palette to plot the box plot
my_pal = {"versicolor": "g", "setosa": "b", "virginica":"m"}
sns.boxplot( x=df["species"], y=df["sepal_length"], palette=my_pal)
