from models.question import Question
from utils.validators import validate_choice
from utils.file_ops import save_questions, load_questions
from analysis.analyzer import analyze_score

def add_sample_questions():
    q1 = Question("Capital of India?", ["Delhi", "Mumbai", "Chennai"], "Delhi")
    q2 = Question("2 + 2?", ["3", "4", "5"], "4")
    return [q1, q2]

def start_quiz(questions):
    score = 0

    for q in questions:
        q.display()
        choice = input("Enter option: ")

        if not validate_choice(choice, len(q._Question__options)):
            print("Invalid choice")
            continue

        if q.check_answer(int(choice)):
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    analyze_score(score, len(questions))


def menu():
    questions = load_questions()

    if not questions:
        questions = add_sample_questions()
        save_questions(questions)

    while True:
        print("\n1. Start Quiz")
        print("2. Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            start_quiz(questions)
        elif ch == "2":
            break
        else:
            print("Invalid choice")

menu()