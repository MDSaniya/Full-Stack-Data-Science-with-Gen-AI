import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

dataset = pd.read_csv(r"C:\WORK-DONE-DSNI\1st May\Data.csv")

# x - independent variable
x = dataset.iloc[:, :-1].values

# y dependent variable/ iloc = indexlocation
y = dataset.iloc[:,3].values

#parameter tuning
#from sklearn.impute import SimpleImputer
#imputer = SimpleImputer() #mean

#from sklearn.impute import SimpleImputer
#imputer = SimpleImputer(strategy = 'median')

from sklearn.impute import SimpleImputer
imputer = SimpleImputer(strategy = 'most_frequent')

imputer = imputer.fit(x[:,1:3])
x[:,1:3] = imputer.transform(x[:,1:3])

from sklearn.preprocessing import LabelEncoder
labelencoder_x = LabelEncoder()

x[:,0] = labelencoder_x.fit_transform(x[:,0])

labelencoder_y = LabelEncoder()
y = labelencoder_y.fit_transform(y)

from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x,y,train_size=0.8, test_size=0.2, random_state=0)
#random_state = 0 it will fix the value it doesnt change for every run || and we mention either test_size or train_size