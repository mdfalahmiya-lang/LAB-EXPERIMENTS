# Simple Chatbot using NLP
# To create a simple chatbot that answers questions using Natural Language Processing.

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def reply(text):
    sim = cosine_similarity(vec.transform([text.lower()]), matrix)[0]
    if sim.max() < 0.3:
        return 'Sorry, I did not understand that.'
    return knowledge[questions[sim.argmax()]]

if __name__ == "__main__":
    knowledge = {
        'hello hi hey good morning': 'Hello! How can I help you today?',
        'what is your name who are you': 'I am CampusBot, a simple NLP chatbot.',
        'what is artificial intelligence': 'AI is the ability of machines to perform tasks that normally need human intelligence.',
        'what is machine learning': 'Machine learning lets computers learn patterns from data without explicit programming.',
        'what courses are offered in cse': 'CSE offers Programming, Data Structures, Operating Systems, AI and more.',
        'when are the exams': 'Exam schedules are published on the university portal.',
        'bye goodbye see you': 'Goodbye! Have a great day.',
    }
    questions = list(knowledge.keys())
    vec = TfidfVectorizer(stop_words=['the','is','are','a','an','me','tell','does','how','which','to','of'])
    matrix = vec.fit_transform(questions)


    for user in ['Hi there', 'Who are you?', 'Tell me what is machine learning', 'Which courses does CSE offer',
                 'How is the weather?', 'Bye']:
        print('User :', user)
        print("Bot  :", reply(user), "\n")
