easy_questions = {
    "Name of Capital of India" : "new delhi",
    "What is 5!" : "120",
    "How many states are in India" : "29",
    "Name of Indian Flag" : "tiranga",
    "Who is Prime Minister of India" : "narendra modi",
}

moderate_questions = {
    "Which planet is known as the Red Planet?" : "mars",
    "What is the capital of Australia?" : "canberra",
    "Which element has the chemical symbol Au?" : "gold",
    "Who wrote Romeo and Juliet?" : "william shakespeare",
    "Which ocean is the largest?" : "pacific ocean",
}

difficult_questions = {
    "Which country has the longest coastline in the world?" : "canada",
    "Which element has the highest melting point?" : "tungsten",
    "Which layer of Earth's atmosphere contains the ozone layer?" : "stratosphere",
    "What is the only metal that is liquid at standard room temperature?" : "mercury",
    "Which is the deepest ocean trench on Earth?": "mariana trench"
    }

dicts = [easy_questions, moderate_questions, difficult_questions]

def ques():
    for emd in dicts:
        for question in emd:
            print("DEBUG: Question is about to print")
            print(question)
            answer = input("Enter answer: ").lower()
            if answer == easy_questions[question]:
                score += 1
        print(f"Your score is {score}/5")
        exit()

easy_questions.ques()
# score = 0
# while True:
#     print("======Welcome to Quizz Game======")
#     print("Choose Difficulty level")
#     print("1.) Easy Mode")
#     print("2.) Moderate Mode")
#     print("3.) Difficult Mode")

#     choice = int(input("Choose Difficulty Level: "))

#     if choice == 1:
#         print("Easy Mode")
#         for question in easy_questions:
            # print("DEBUG: Question is about to print")
            # print(question)
            # answer = input("Enter answer: ").lower()
            # if answer == easy_questions[question]:
            #     score += 1
#         print(f"You scored: {score}/5")
#         exit()

#     elif choice == 2:
#         print("Easy Mode")
#         for question in moderate_questions:
#             print("DEBUG: Question is about to print")
#             print(question)
#             answer = input("Enter answer: ").lower()
#             if answer == moderate_questions[question]:
#                 score += 1
#         print(f"You scored: {score}/5")
#         exit()
#     if choice == 3:
#         print("Easy Mode")
#         for question in difficult_questions:
#             print("DEBUG: Question is about to print")
#             print(question)
#             answer = input("Enter answer: ").lower()
#             if answer == difficult_questions[question]:
#                 score += 1
#         print(f"You scored: {score}/5")
#         exit()
#     else:
#         print("Choose valid option!")

