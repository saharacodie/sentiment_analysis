from textblob import TextBlob
from newspaper import Article

url='https://www.khaleejtimes.com/world/asia/two-fire-incidents-in-central-philippines-raze-20-houses-kill-a-25-year-old'
article=Article(url)

article.download()
article.parse()
article.nlp()

text=article.summary
print(text)

blob=TextBlob(text)
sentiment=blob.sentiment.polarity
print(sentiment)
