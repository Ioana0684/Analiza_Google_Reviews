Analiza Google Reviews

Acest proiect analizează recenziile Google pentru o companie locală, folosind Python, SerpAPI și Machine Learning.
Scopul a fost să vedem dacă putem prezice ratingurile oferite de clienți doar pe baza textelor din recenzii și să comparăm rezultatele cu ratingul mediu afișat pe Google.

Funcționalități

✅ Preluarea recenziilor Google prin SerpAPI

✅ Salvarea datelor brute într-un fișier .csv

✅ Curățarea și procesarea recenziilor:

eliminare duplicate și valori lipsă

eliminare recenzii prea scurte sau irelevante

normalizare text (lowercase, fără caractere speciale/link-uri)

✅ Transformarea textului în vectori numerici cu TF-IDF

✅ Construirea unui model de regresie liniară (Linear/Ridge Regression)

✅ Evaluarea performanței cu metrici standard:

R²

MSE (Mean Squared Error)

MAE (Mean Absolute Error)

✅ Compararea ratingului prezis cu ratingul mediu afișat pe Google

Tehnologii folosite

Python 3.10+

Pandas – manipulare date

scikit-learn – ML & evaluare modele

SerpAPI – colectare date din Google Maps/Reviews

Regex – curățare și procesare text
