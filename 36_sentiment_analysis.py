# Sentiment Analysis using NLP
# To classify a sentence as positive or negative using Natural Language Processing.

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

if __name__ == "__main__":
    texts = ['I love this movie, it is fantastic', 'What a great and wonderful film',
             'Absolutely amazing acting and story', 'I really enjoyed it, brilliant',
             'This is the best day ever', 'Such a happy and lovely experience',
             'I hate this movie, it is terrible', 'What a boring and awful film',
             'Worst acting and a horrible story', 'I really disliked it, very bad',
             'This is the worst day ever', 'Such a sad and disappointing experience']
    labels = [1]*6 + [0]*6                       # 1 = positive, 0 = negative

    model = make_pipeline(TfidfVectorizer(), LogisticRegression(C=10))
    model.fit(texts, labels)

    tests = ['The story was wonderful and I loved it',
             'This was a terrible, boring movie',
             'What a lovely day',
             'I hate the awful ending']
    for t in tests:
        p = model.predict_proba([t])[0]
        print(f"{t!r:45} -> {'Positive' if p[1] > 0.5 else 'Negative'}  (confidence {max(p):.2f})")
