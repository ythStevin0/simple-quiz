playing = input("Do you wanna play? (yes/no)")

if playing.lower() != "yes":
    quit()

print("Ok, let's play!")
score = 0

answer = input("1. What does DPR stand for?")
if answer.lower() == "dewan perwakilan rakyat":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("2. What does BoF stand for?")
if answer.lower() == "board of peace":
    print("Correct!")
    score += 1
else:    
    print("Wrong!")

answer = input("3. What does PSI stand for?")
if answer.lower() == "partai solidaritas indonesia":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("You got " + str(score) + " questions correct!")