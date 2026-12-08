print("================================")
print("       WELCOME TO QUIZ")
print("================================")

name = input("Enter your name: ")

print("Hello", name)
print("Let's start the quiz!")

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Delhi", "Chennai", "Hyderabad"],
        "answer": "b"
    },
    {
        "question": "Which language is used for AI?",
        "options": ["HTML", "CSS", "Python", "XML"],
        "answer": "c"
    },
    {
        "question": "What is the output of 5 ** 2?",
        "options": ["10", "25", "15", "20"],
        "answer": "b"
    }
]

score = 0

for q in questions:
    print(q["question"])

    for i in range(len(q["options"])):
        print(chr(97 + i) + ".", q["options"][i])

    user_answer = input("Enter your answer: ").lower()

    if user_answer == q["answer"]:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")

print("Your final score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100

print("Your percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent performance!")
elif percentage >= 50:
    print("Good attempt!")
else:
    print("Keep practising!")
