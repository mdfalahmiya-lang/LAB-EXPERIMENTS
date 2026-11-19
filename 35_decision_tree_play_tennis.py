# Decision Tree for a Simple Classification Problem
# To build a decision tree that decides whether to play tennis from the weather conditions.

import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

if __name__ == "__main__":
    data = pd.DataFrame({
        'Outlook':  ['Sunny','Sunny','Overcast','Rain','Rain','Rain','Overcast','Sunny','Sunny','Rain','Sunny','Overcast','Overcast','Rain'],
        'Temp':     ['Hot','Hot','Hot','Mild','Cool','Cool','Cool','Mild','Cool','Mild','Mild','Mild','Hot','Mild'],
        'Humidity': ['High','High','High','High','Normal','Normal','Normal','High','Normal','Normal','Normal','High','Normal','High'],
        'Windy':    [0,1,0,0,0,1,1,0,0,0,1,1,0,1],
        'Play':     ['No','No','Yes','Yes','Yes','No','Yes','No','Yes','Yes','Yes','Yes','Yes','No']})

    X = pd.get_dummies(data.drop('Play', axis=1))
    y = data['Play']
    model = DecisionTreeClassifier(criterion='entropy', random_state=0).fit(X, y)

    print('Training accuracy:', model.score(X, y))
    print(export_text(model, feature_names=list(X.columns)))
    new = pd.DataFrame([{'Outlook':'Sunny','Temp':'Cool','Humidity':'Normal','Windy':0}])
    new = pd.get_dummies(new).reindex(columns=X.columns, fill_value=0)
    print('Play tennis on a Sunny, Cool, Normal humidity, no-wind day? ->', model.predict(new)[0])
