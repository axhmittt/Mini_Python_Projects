
print("===== QUIZ GAME =====")
quiz = {
    "What is capital of India?" : "delhi",
    "What is 2+2?" : "4",
    "Which language are we learning?" : "python"
}

score = 0

for question in quiz:
    print("\n" + question)

    ans = input("Enter answer:").lower()

    if ans == quiz[question]:
        print("Correct Answer✅")
        score += 1
    else:
        print("Wrong Answer")
        print("Correct answer was:", quiz[question])
    
print("\n==== RESULT ====")
print("Your final score is score:", score)
print("Total Questions:", len(quiz))
