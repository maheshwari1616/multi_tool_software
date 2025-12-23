import time
import pandas as pd
import requests
from bs4 import BeautifulSoup
import nltk
from nltk.corpus import stopwords
from nltk.cluster.util import cosine_distance
import numpy as np
import networkx as nx
import random
from sklearn.preprocessing import StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


print("-------------------------------------------------------Welcome to WEB-JACK-------------------------------------------------------")
time.sleep(3)
#print("")


var1 = True

while var1:
    print("1. Web-Scraper")
    time.sleep(1)
    print("2. Fake E-Mail Detector")
    time.sleep(1)
    print("3. Fake URL Detector")
    time.sleep(1)
    print("4. Text Summary Generator")
    time.sleep(1)
    print("5. News Monitor")
    time.sleep(1)

    l=int(input("Enter the Number to perform Respective Operation : "))
    

    match l:
        case 1:
            Kk = input("Enter the URL : ")
            req = requests.get(Kk)
            soup = BeautifulSoup(req.content, "html.parser")
            print(soup.prettify())
            file = open('data.txt','w')
            file.write = soup.prettify()
            file.close()

        case 2:
            df = pd.read_csv('mail_data.csv')
            #print(df)
            data = df.where((pd.notnull(df)),'')
            #data.head(10)
            #data.info()
            #data.shape
            data.loc[data['Category']=='spam','Category',]= 0
            data.loc[data['Category']=='ham','Category',]= 1
            X = data['Message']
            Y = data['Category']
            X_train, X_test, Y_train,Y_test = train_test_split(X,Y, test_size=0.2, random_state = 3)
            feature_extraction = TfidfVectorizer(min_df = 1, stop_words= 'english', lowercase = True)

            X_train_features = feature_extraction.fit_transform(X_train)
            X_test_features = feature_extraction.transform(X_test)

            Y_train = Y_train.astype('int')
            Y_test = Y_test.astype('int')
            model = LogisticRegression()
            model.fit(X_train_features, Y_train)
            prediction_on_training_data = model.predict(X_train_features)
            accuracy_on_training_data = accuracy_score(Y_train, prediction_on_training_data)
            prediction_on_test_data = model.predict(X_test_features)
            accuracy_on_test_data = accuracy_score(Y_test, prediction_on_test_data)
            #print("Accuracy",model.score(X_test_features, Y_test))
            input_your_mail =[input("Enter the E-Mail : ")]

            input_data_features = feature_extraction.transform(input_your_mail)

            prediction = model.predict(input_data_features)
            #print(prediction)
            if(prediction[0]==1):
                print('Ham mail')
            else:
                print('Spam mail')

        case 3:
            urls_data = pd.read_csv("urls_ndataset.csv")
            def makeTokens(f):
                tkns_BySlash = str(f.encode('utf-8')).split('/')
                total_Tokens = []
                for i in tkns_BySlash:
                    tokens = str(i).split('-')
                    tkns_ByDot = []
                    for j in range (0,len(tokens)):
                        temp_Tokens = str(tokens[j]).split('.')
                        tkns_ByDot = tkns_ByDot + temp_Tokens
                    total_Tokens = total_Tokens + tokens + tkns_ByDot
                total_Tokens = list(set(total_Tokens))
                if 'com' in total_Tokens:
                    total_Tokens.remove('com')
                return total_Tokens
            y = urls_data["label"]
            url_list = urls_data["url"]
            vectorizer = TfidfVectorizer(tokenizer=makeTokens ,token_pattern=None)
            X = vectorizer.fit_transform(url_list)
            X_train, X_test, y_train, y_test= train_test_split(X,y,test_size=0.2, random_state=42)
            logit = LogisticRegression(max_iter=1000)
            logit.fit(X_train, y_train)
            #print("Accuracy",logit.score(X_test, y_test))
            X_predict = [input("Enter the URL : ")]
            X_predict = vectorizer.transform(X_predict)
            New_predict = logit.predict(X_predict)
            print(New_predict)

        case 4:
            def read_article(file_name):
                file = open(file_name,"r")
                sentences.pop()
                return sentences

            def sentence_similarity(sent1,sent2,stopwords=None):
                if stopwords is None:
                    stopwords=[]
                sent1 = [w.lower() for w in sent1]
                sent2 = [w.lower() for w in sent2]
                all_words = list(set(sent1+sent2))

                vector1= [0] * len(all_words)
                vector2= [0] * len(all_words)
                for w in sent1:
                    if w in stopwords:
                        continue
                    vector1[all_words.index(w)] += 1
                for w in sent2:
                    if w in stopwords:
                        continue
                    vector2[all_words.index(w)] += 1
                return 1-cosine_distance(vector1,vector2)

            def gen_sim_matrix(sentences,stop_words):
                similarity_matrix = np.zeros((len(sentences),len(sentences)))
                for idx1 in range(len(sentences)):
                    for idx2 in range(len(sentences)):
                        if idx1 == idx2:
                            continue
                        similarity_matrix[idx1][idx2]=sentence_similarity(sentences[idx1],sentences[idx2],stop_words)
        
                return similarity_matrix

            def generate_summary(file_name,top_n=5):
                stop_words=stopwords.words('english')
                summarize_text = []
                sentences = read_article(file_name)
                sentence_similarity_matrix=gen_sim_matrix(sentences,stop_words)
                sentence_similarity_graph=nx.from_numpy_array(sentence_similarity_matrix)
                scores = nx.pagerank(sentence_similarity_graph)
                ranked_sentences = sorted(((scores[i],s)for i,s in enumerate(sentences)),reverse=True)
                for i in range(top_n):
                    summarize_text.append(" ".join(ranked_sentences[i][1]))
                print("Summary \n",". ".join(summarize_text))

            generate_summary(input("Enter the file name : "), 2)


        case 5:
            from pygooglenews import GoogleNews
            def get_titles(search):
                gn = GoogleNews(country= 'IND')
                search = gn.search(search)
                newsitems = search['entries']
                for item in newsitems:
                    print(item.title)
                return

            get_titles(input("Enter the news topic to get World-wide Headlines : "))

        case _:
            print("Choose the valid Option.")

    time.sleep(2)
    res1 = str(input("Enter any key to exit the application or enter Y to get Navigation bar : "))
    if res1 == "Y" or res1 == "y":
        var1=True
    else:
        var1=False
        print("-------------------------------------------------------Thankyou-------------------------------------------------------")
        time.sleep(5)
        print("end")
















