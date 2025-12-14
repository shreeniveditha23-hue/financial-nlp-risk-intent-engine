
from transformers import pipeline

nlp = pipeline("sentiment-analysis")

def analyze(text):
    return nlp(text)

if __name__ == "__main__":
    print("Context-Aware NLP System")
    while True:
        text = input("Enter text (exit to quit): ")
        if text.lower() == "exit":
            break
        print(analyze(text))
