#Program 2.14: Python Code for Feature Extraction using PCA
from sklearn import decomposition, datasets
from sklearn.preprocessing import StandardScaler

# Load the breast cancer dataset
dataset = datasets.load_breast_cancer()

# Load the features
ds = dataset.data
print("\n BREAST CANCER DATASET")
print(" ----------------------")
# View the data
print(ds)

# View the shape of the dataset
print("Shape of the dataset : ", ds.shape)

# Standardize features - Create a scaler object
sc = StandardScaler()

# Fit the scaler to the features and transform
ds_new = sc.fit_transform(ds)

# Create a pca object with the 2 components as a parameter
pca = decomposition.PCA(n_components=2)
# Fit the PCA and transform the data
ds_new_pca = pca.fit_transform(ds_new)

# View the new feature data
print("\n NEW EXTRACTED DATASET")
print(" --------------------------")
print(ds_new_pca)
# View the new feature data's shape
print("Shape of the new dataset : ", ds_new_pca.shape)
