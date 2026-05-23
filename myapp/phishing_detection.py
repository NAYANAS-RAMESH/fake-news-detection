import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from myapp import feature_extraction
from myapp.models import ReportUrl


def getResult(url):

    print(url,"-----------------------------------------")
    #Importing dataset
    data = pd.read_csv('C:\\Users\\91815\\PycharmProjects\\facetedcybersecurity\\myapp\\Dataset\\dataset.csv',delimiter=",")

    #Seperating features and labels
    X = np.array(data.iloc[: , :-1])
    y = np.array(data.iloc[: , -1])

    print(type(X))
    #Seperating training features, testing features, training labels & testing labels
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2)
   # classifier = RandomForestClassifier()
    classifier = LogisticRegression()
    classifier.fit(X_train, y_train)
    score = classifier.score(X_test, y_test)
    score = score*100
    print(score,"::::::::::::score")

    X_new = []

    X_input = url
    X_new=feature_extraction.generate_data_set(X_input)
    X_new = np.array(X_new).reshape(1,-1)

    analysis_result = ""

    try:
        prediction = classifier.predict(X_new)
        print(prediction)
        if prediction == -1:
            analysis_result = "Phishing URL"
        elif prediction == 0:
            analysis_result = "This website has been detected as Suspecious"
        else:
            analysis_result = "This website has been detected as Legitimate URL"
    except Exception as a:
        print(a)
        analysis_result = "This website has been detected as Phishing URL"

    # print(analysis_result)

    return analysis_result
# getResult("https://cazifeseitte-4157.vercel.app/ruu.html/hwkls.html")