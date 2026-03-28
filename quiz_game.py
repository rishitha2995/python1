import random
questions = [
    {"question": "What is the capital of India?",
     "options": ["a) Mumbai", "b) Delhi", "c) Chennai"],
     "answer": "b"},

    {"question": "Which language is used for web development?",
     "options": ["a) Python", "b) HTML", "c) C++"],
     "answer": "b"},

    {"question": "What is 5 + 3?",
     "options": ["a) 6", "b) 8", "c) 10"],
     "answer": "b"},

    {"question": "Which planet is known as the Red Planet?",
     "options": ["a) Earth", "b) Mars", "c) Venus"],
     "answer": "b"},

    {"question": "Who is the father of computers?",
     "options": ["a) Charles Babbage", "b) Newton", "c) Einstein"],
     "answer": "a"},

    {"question": "Which is the largest ocean?",
     "options": ["a) Atlantic", "b) Indian", "c) Pacific"],
     "answer": "c"},

    {"question": "What is the square root of 64?",
     "options": ["a) 6", "b) 8", "c) 10"],
     "answer": "b"},

    {"question": "Which gas do plants use?",
     "options": ["a) Oxygen", "b) Nitrogen", "c) Carbon dioxide"],
     "answer": "c"},

    {"question": "Which is the fastest land animal?",
     "options": ["a) Lion", "b) Tiger", "c) Cheetah"],
     "answer": "c"},

    {"question": "Which country invented the computer?",
     "options": ["a) USA", "b) UK", "c) Germany"],
     "answer": "b"}
]
score = 0
print(" Welcome to the Quiz Game!\n")

# Shuffle all questions
random.shuffle(questions)

# Ask all 10 questions
for i, q in enumerate(questions, 1):
    print(f"{i}. {q['question']}")

    for option in q["options"]:
        print(option)

    answer = input("Enter answer (a/b/c): ")

    if answer.lower() == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer is {q['answer']}\n")

# Final Score
print(f"🏁 Your final score is: {score} / 10")
