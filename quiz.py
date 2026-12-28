# -------------------------------
# Python Quiz Game
# -------------------------------

questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "2. Which language is used for Python programming?",
        "options": ["A. HTML", "B. Java", "C. Python", "D. CSS"],
        "answer": "C"
    },
    {
        "question": "3. Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "4. Which data type stores True or False values?",
        "options": ["A. String", "B. Integer", "C. Boolean", "D. Float"],
        "answer": "C"
    },
    {
        "question": "5. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "answer": "C"
    }
]

score = 0

print("=" * 40)
print("      WELCOME TO PYTHON QUIZ")
print("=" * 40)

name = input("Enter your name: ")
print(f"\nHello {name}! Let's start the quiz.\n")

for q in questions:
    print(q["question"])
    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer is {q['answer']}.\n")

print("=" * 40)
print("             QUIZ OVER")
print("=" * 40)

print(f"Player : {name}")
print(f"Score  : {score}/{len(questions)}")

percentage = (score / len(questions)) * 100
print(f"Percentage : {percentage:.2f}%")

if percentage == 100:
    print("🏆 Outstanding! Perfect Score!")
elif percentage >= 80:
    print("🎉 Excellent!")
elif percentage >= 60:
    print("👍 Good Job!")
elif percentage >= 40:
    print("🙂 Keep Practicing!")
else:
    print("📚 Better luck next time!")

print("\nThanks for playing!")