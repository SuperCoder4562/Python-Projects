import random
name = input("What is your name")
print("Hi " + name)
answer = random.randint(1,100)

for i in range(10): 
    
    guess = input("Guess a number from 1-100")
    guess = int(guess)

    print(f"You guessed {guess}")

    if guess == answer:
        print("You got it correct")
        print(f"The correct answer is {answer}")
        break
    elif guess > answer:
        print("The answer is smaller")
    elif guess < answer:
        print("The answer is larger")

if guess == answer:
    print(f"Great Job! You won 2,000!")
else:
    print(f"Its okay. Now your in dept of $10,000😈")
          
    
    
