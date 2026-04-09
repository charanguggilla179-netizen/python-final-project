import json

def save_data(data):
    with open("quiz.json", "w") as f:
        json.dump(data, f)

def load_data():
    try:
        with open("quiz.json", "r") as f:
            return json.load(f)
    except:
        return []

    def validate_choice(choice, total):
        if not choice.isdigit():
            return False
        return 1 <= int(choice) <= total

    from utils.file_ops import save_data, load_data

    data = load_data()

    while True:
        print("1.Add 2.Exit")
        ch = input()

        if ch == "1":
            q = input("Enter question: ")
            data.append(q)
            save_data(data)
        else:
            break