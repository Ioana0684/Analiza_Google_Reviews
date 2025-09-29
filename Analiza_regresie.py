import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
from sklearn.model_selection import train_test_split
import numpy as np

df = pd.read_csv("recenzii_curat.csv", encoding="utf-8")

# Pregătirea datelor
texts = df["Comentariu"].fillna("")
ratings = df["Rating"]

#transformam textul in vectori TF-IDF
tfidf = TfidfVectorizer(max_features=1000)
X_text = tfidf.fit_transform((df["Comentariu"]))

#Normalizam lungimea recenziei
review_length = df["Comentariu"].apply(len).values.reshape(-1,1)
X = np.hstack([X_text.toarray(), review_length])


#impartim datele in train/test
X_train, X_test, y_train, y_test = train_test_split(X, ratings, test_size=0.2, random_state=146)

#modelul de regresie liniara
model = LinearRegression()
model.fit(X_train, y_train)

#predictii
y_pred = model.predict(X_test)


print("R^2", r2_score(y_test, y_pred))
print("MSE", mean_squared_error(y_test, y_pred))
print("MAE", mean_absolute_error(y_test, y_pred))

#comparam media prezisa cu rating-ul Google afisat
google_rating = 4.8
predicted_mean = y_pred.mean()
print("Google Rating", google_rating)
print("Rating prezis medie", y_pred.mean())