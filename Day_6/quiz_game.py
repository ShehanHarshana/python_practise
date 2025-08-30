import random

questions = {
    1: {"question": "who is the president of sri lanka", "answer": "AKD"},
    2: {"question": "who is the ceo of meta", "answer": "mark sukerburg"}
}

while True:
    que_list = [i for i in questions.keys()]

    choice = random.choice(que_list)

    user_answer = input(questions[choice]["question"])

    if user_answer == questions[choice]["answer"]:

        print(f"your answer is correct {questions[choice]['answer']}")
    else:
        print("your answer is incorrect ")
        break
