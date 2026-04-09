import numpy as np

def score_analysis(scores):
    arr = np.array(scores)
    print("Average:", np.mean(arr))
    print("Max:", np.max(arr))import pandas as pd

def create_report(scores):
    df = pd.DataFrame(scores, columns=["Scores"])
    print(df.describe())
    import matplotlib.pyplot as plt

    def plot_scores(scores):
        plt.hist(scores)
        plt.title("Score Distribution")
        plt.show()
        from models.question import Question
        from utils.validators import validate_choice
        from analysis.analyzer import score_analysis

        questions = [
            Question(1, "2+2?", ["3", "4", "5"], "4"),
            Question(2, "Capital of India?", ["Delhi", "Mumbai", "Chennai"], "Delhi")
        ]

        scores = []

        score = 0

        for q in questions:
            q.display()
            choice = input("Enter choice: ")

            if validate_choice(choice, len(q.options)):
                if q.check(int(choice)):
                    score += 1

        scores.append(score)

        print("Final Score:", score)