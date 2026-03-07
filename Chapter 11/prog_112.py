#Program 11.2: Python Code for Performing Text Analytics
#Importing necessary library
import nltk
import matplotlib.pyplot as plt

# sample text for performing tokenization
text = "I felt very happy because I saw the others have felt very happy and because I knew I should feel very happy, but I wasn't really happy"
print("The Text Is : ",text)

# importing word_tokenize from nltk
from nltk.tokenize import word_tokenize
# Passing the text into word tokenize for breaking the sentences
token = word_tokenize(text)
print("\n\n The Individual Words in the Text Is : ", token)

# Importing FreqDist library from nltk and passing token into FreqDist
from nltk.probability import FreqDist
# finding the frequency distribution of the tokenized text
fdist = FreqDist(token)
print("\n\n Total Frequency Distribution : ", fdist)

# To find the frequency of top 5 words in the text
fdist1 = fdist.most_common(5)
print("\n\n Frequency Distribution of Top 5 Words : \n", fdist1)

# Frequency Distribution Plot
fdist.plot(20,cumulative=False,title='Frequency Distribution Plot')
plt.show()

# Generating List of Stopwords
from nltk.corpus import stopwords
stop_words=set(stopwords.words("english"))
print("\n List of Stopwords : \n", stop_words)

# Segregating Words from the text which are Stopwords and not Stopwords 
f1=[]
f2=[]
for w1 in token:
    if w1 not in stop_words:
        f1.append(w1)
print("\n Filtered Sentence:", f1)
for w2 in token:
    if w2 in stop_words:
        f2.append(w2)  
print("\n Tokenized Sentence:", f2)

#Part-of-Speech Tagging
s=nltk.pos_tag(token)
print("\n\n Part-Of-Speech Tagging : \n", s)
