# import pandas as pd
# df=pd.read_csv("sales.csv")

# print("Dataset Loaded")
# print(df.tail())

import pandas as pd
# print("Data procesing started")

df=pd.read_csv("sales.csv")
print(df)

# df['Date']=pd.to_datetime(df['Date'])
# # print(df)

# # print(df.isnull().sum())

# df=df.drop_duplicates()
# # print(df)

# df['Day']=df['Date'].dt.day  #isme ek new feature/column bn jayega Day ka
# df['Month']=df['Date'].dt.month  #isme ek new feature/column bn jayega month ka
# df['Year']=df['Date'].dt.year  #isme ek new feature/column bn jayega Year ka
# df['DayOfWeek']=df['Date'].dt.dayofweek  #isme ek new feature/column bn jayega Day of week ka
# df['Quarter']=df['Date'].dt.quarter  #isme ek new feature/column bn jayega Year ka

# df['Product']=df['Product'].astype('category').cat.codes #cat.codes categorical data ko numerical me convert krega
# df['Region']=df['Region'].astype('category').cat.codes 

# df.to_csv("cleaned_sales.csv",index=False) #jab pandas me CSV save krte hai toh pandas ek extra index column save ho jata hai....index=False woh column nhi save hone deta
# print(df.shape[0])
# # print(df.head())

# # df=df.drop('Date',axis=1)
# # print(df.head())

# #Yaha tak pura data processing complete ho gya

# # Numeric Feature distribution
# import matplotlib.pyplot as plt
# import seaborn as sns
# numeric_cols=df.select_dtypes(include=['int64','float64']).columns
# for col in numeric_cols:
#     plt.figure(figsize=(6,4))
#     sns.histplot(df[col],kde=True,bins=30)
#     plt.title(f"Distribution of {col}")
#     plt.show()

# # Categorical Feature distribution
# categorical_cols=['Product','Region']
# for col in numeric_cols:
#     plt.figure(figsize=(6,4))                    #  ->Jabki humne phle hi categorical data numerical me change kr diya hai isliye ye code ka koi jarurat nhi hai
#     sns.boxplot(x=col,y='Sales',data=df)  
#     plt.title(f"count of {col}")
#     plt.show()

# plt.figure(figsize=(10,6))
# sns.heatmap(df.corr(),annot=True,cmap='coolwarm',fmt=".2f")
# plt.title("Correlation Heatmap")
# plt.show()

# plt.figure(figsize=(12,6))
# monthly_sales=df.groupby(['Year','Month'])['Sales'].sum().reset_index() #->iss line se year,month ko group karenge or sales ko sum karenge for column each group
# monthly_sales['Year-Month']=monthly_sales['Year'].astype(str) + '-' + monthly_sales['Month'].astype(str)
# # monthly_sales['Month'].astype(str)
# sns.lineplot(data=monthly_sales,x='Year-Month',y='Sales',marker='o')
# plt.xticks(rotation=45)  #->rotate the x-axis labels by 45 degrees
# plt.title("Monthly Sales Trend")
# plt.xlabel("Year-Month")
# plt.ylabel("Total Sales")
# plt.show()


# plt.figure(figsize=(8,5))
# product_sales=df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
# sns.barplot(x=product_sales.index, y=product_sales.values)
# plt.title("Total Sales by Product")
# plt.xlabel("Product Code")
# plt.ylabel("Total Sales")
# plt.show()

# plt.figure(figsize=(8,5))
# region_sales=df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
# sns.barplot(x=region_sales.index, y=region_sales.values)
# plt.title("Total Sales by Product")
# plt.xlabel("Region Code")
# plt.ylabel("Total Sales")
# plt.show()

# plt.figure(figsize=(8,5))
# dow_sales=df.groupby('DayOfWeek')['Sales'].sum()
# sns.barplot(x=dow_sales.index, y=dow_sales.values)
# plt.title("Total Sales by day of week")
# plt.xlabel("Day of week")
# plt.ylabel("Total Sales")
# plt.show()

# plt.figure(figsize=(8,5))
# quarter_sales=df.groupby('Quarter')['Sales'].sum()
# sns.barplot(x=quarter_sales.index, y=quarter_sales.values)
# plt.title("Total Sales by quarter")
# plt.xlabel("Quarter")
# plt.ylabel("Total Sales")
# plt.show()

# sns.pairplot(df)
# plt.show()

# # Tareget Variable=Sales
# # Feature include:
# # Numeric features: quamtity,Price,Day,month,Year,DayOfWeek,Quarter
# # Encoded categorical value(later changes in numerical value):-Product(Mobile:1,Laptop:2,Tablet:3),Region(East:0,West:1,North:2,South:3)
# # Goal=Predict sales based on these feature

# if 'Date' in df.columns:
#     df=df.drop('Date',axis=1)

# print(df.dtypes)

# # Split data into train and test
# from sklearn.model_selection import train_test_split

# X=df.drop('Sales',axis=1)
# y=df['Sales']                            

# if len(df)<10:
#     print("WARNING: Dataset too small,using full dataset for training")
#     X_train,X_test,y_train,y_test=X,X,y,y
# else:
#     X_train,X_test,y_train,y_test=train_test_split(X,y, test_size=0.2, random_state=42)

# # Train Models

# # Linear Regression
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_squared_error , r2_score
# import numpy as np
# lr_model=LinearRegression()
# lr_model.fit(X_train,y_train)

# y_pred=lr_model.predict(X_test)

# rmse=np.sqrt(mean_squared_error(y_test,y_pred))
# print("Linear Regression:", rmse)
# print("R2 Score:",r2_score(y_test,y_pred))

# # Random Forest Regression(it is better of non-linear relationship)
# from sklearn.ensemble import RandomForestRegressor
# rf_model=RandomForestRegressor(n_estimators=100,random_state=42)
# rf_model.fit(X_train,y_train)
# y_pred_rf=rf_model.predict(X_test)
# rmse=np.sqrt(mean_squared_error(y_test,y_pred_rf))
# print("Linear Regression:", rmse)
# print("R2 Score:",r2_score(y_test,y_pred_rf))

# # Feature importance=For tree-based models like random forest,you can check which features impact sales most.
# import pandas as pd
# import matplotlib.pyplot as plt
# feature_importance=pd.Series(rf_model.feature_importances_,index=X.columns)
# feature_importance.sort_values().plot(kind='barh',figsize=(8,6))
# plt.title("Feature Importance for Sales prediction")
# plt.show()


# import pickle
# with open("sales_model.pkl","wb") as f:
#     pickle.dump(rf_model,f)
# print("Random Forestt model saved as 'sales_model.pkl'")

# with open("sales_model.pkl", "rb") as f:
#     loaded_model = pickle.load(f)

# # Predict with loaded model
# sample_input = X.iloc[0:1]  # first row as example
# predicted_sales = loaded_model.predict(sample_input)
# print("Predicted Sales:", predicted_sales)