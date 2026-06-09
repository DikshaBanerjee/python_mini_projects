def run_quiz():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A) London", "B) Berlin", "C) Paris", "D) Madrid"],
            "answer": "C) Paris"
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["A) Earth", "B) Jupiter", "C) Mars", "D) Saturn"],
            "answer": "B) Jupiter"
        },
        {
            "question": "Who wrote 'To Kill a Mockingbird'?",
            "options": ["A) Harper Lee", "B) Mark Twain", "C) Ernest Hemingway", "D) F. Scott Fitzgerald"],
            "answer": "A) Harper Lee"
        }
    ]
    score = 0

    for q in questions:
        print(q["question"])
        for option in q["options"]:
            print(option)
        user_answer = input("Your answer: ")
        if user_answer.strip().upper() == q["answer"][0]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is {q['answer']}")
        print()

    print(f"Your final score is {score}/{len(questions)}")        

run_quiz()

