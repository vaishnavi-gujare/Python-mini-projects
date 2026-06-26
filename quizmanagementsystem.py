quiz = (
    ("who wrote the play romeo and juliet?", "William Shakespearse", ["William Shakespeare", "Charles Dickens", "Taylor swift", "Justin beber"]),
    ("what is the capital city of japan?", "Tokyo", ["Beijing", "Seoul", "Tokyo", "Bangkok"]),
    ("who painted the Mona Lisa?", "Leonardo da vinci", ["Pablo Picasso", "Leonardo da Vinci", "Vincent van Gogh", "Michelangelo"]),
    ("which animal has no brain & heart?", "Jellyfish",  ["Starfish", "Jellyfish", "Octopus", "human"]),
    ("who was the first woman PM of india?", "Indira gandhi", ["Indira Gandhi", "Pratibha Patil", "Sarojini Naidu", "Mother Teresa"]),
)
score = 0
print("Quiz Examination System")
for que, ans,options in quiz:
    print(que + " ")
    print("1.", options[0])
    print("2.", options[1])
    print("3.", options[2])
    print("4.", options[3])
    user_ans = input("Enter your answer: ")

    #use strip() and lower() to avoid case sensitivity 
    if user_ans.strip().lower() == ans.lower():
        print("Correct Answer!")
        score += 1
    else:
        print("ohhoo!, Wrong Answer, Better luck next time")
print("RESULT")
print("Total question:",len(quiz))
print("correct Answer:", score)
print("Wrong Answer:", len(quiz) - score)

per = (score / len(quiz)) * 100
print("percentage:", per) 