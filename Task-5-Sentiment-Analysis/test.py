from textblob import TextBlob

text = input("Enter your text: ")

analysis = TextBlob(text)

polarity = analysis.sentiment.polarity
subjectivity = analysis.sentiment.subjectivity

if polarity > 0:
    sentiment = "Positive"
elif polarity < 0:
    sentiment = "Negative"
else:
    sentiment = "Neutral"

print("\n----- Sentiment Analysis -----")
print("Text:", text)
print("Sentiment:", sentiment)
print("Polarity:", polarity)
print("Subjectivity:", subjectivity)