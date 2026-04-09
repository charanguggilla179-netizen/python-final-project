questions = []

q = {
    "id": 1,
    "question": "2+2",
    "options": ["3", "4", "5"],
    "answer": "4"
}

questions.append(q)

for i in questions:
    print(i["question"])
    questions = []

    q = {
        "id": 1,
        "question": "2+2",
        "options": ["3", "4", "5"],
        "answer": "4"
    }

    questions.append(q)

    for i in questions:
        print(i["question"])
        from models.record import Record


        class Question(Record):
            def _init_(self, rid, question, options, answer):
                super()._init_(rid)
                self.question = question
                self.options = options
                self.answer = answer

            def display(self):
                print("\nQ:", self.question)
                for i, opt in enumerate(self.options, 1):
                    print(i, opt)