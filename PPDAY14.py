#HIGHER LOWER GAME
import random

data = [{"name": "Aliko Dangote", "networth": 35,
         "industry": "Agriculture/oil and gas", "country": "Nigeria"},
        {"name": "Mike Adenuga", "networth": 7,
         "industry": "telecommunications", "country": "Nigeria"},
        {"name": "Elon Musk", "networth": 839,
         "industry": "Tesla/SpaceX", "country": "United States"},
        {"name": "Mark Zuckerberg", "networth": 222,
         "industry": "Meta", "country": "United States"},
        {"name": "Bernard Arnault", "networth": 171,
         "industry": "LVMH", "country": "France"},
        {"name": "Jeff Bezos", "networth": 224,
         "industry": "Amazon", "country": "United States"},
        {"name": "Amancio Ortega", "networth": 148,
         "industry": "Inditex", "country": "Spain"}]

def play_game():
    compareA = random.choice(data)
    #print(compareA)

    compareB = random.choice(data)
    #print(compareB)

    score = 0
    guess_correctly = True
    while guess_correctly:

        to_printA = f"{compareA["name"]}, {compareA["industry"]}, from {compareA["country"]}"
        to_printB = f"{compareB["name"]}, {compareB["industry"]}, from {compareB["country"]}"

        print(r"""  ▄▄      ▄▄              ▄▄                        
         ▐█▌▌    ░█▓░            ▐█▌▌                       
         ▐▓█     ▄▄▀▄ ▄▄▄▀█▄▄▄   ▐▓█      ▄▄ ▀▄▄▄  ▄▄ ▄▄█▄  
        ▐▒▒▌▄▄   ▐ ▄▌▐░▓▌ ▐▐█▓ ▌▐▒▒▌▄▄  ▐▄█▌▌ ▐▓░▌  █▄█▌▐▓▄▌
        ░░░▀ ▀░   ▓▌ █▓░▌  █▓▒█ ░░░▀ ▀░ █▓▓  ▄ ▀▀   ▐▓▌ █▀▀▀
        █░▌  ░▓▌▐░▒▌ ░▓▒▌  █░█▌ █░▌  ░▓▌▀░▒█▀   ▄  ▐░▒▌     
        ▐█▌ ▐░█ ██░▄ ▀ ▒░▄▐█░█  ▐█▌ ▐░█  ▀░ ▄ ▄██▌ █ ░      
         ▀   ▀        ▄▀▄ █▓░▌   ▀   ▀      ▀▀▀▀▀ ▀▀        
                     ▐█▀ ▐█░▀                               
                      ▀█▄██▀                                
          ▄▄                                                  
         ▐█▌▌                                                 
         ▐▓█   ▄▄▄█▀▄▄▄   ▄▄▄█  ▄▄    ▄▄    ▄▄ ▀▄▄▄  ▄▄ ▄▄█▄  
        ▐▒▒▌  ▐▓█▌▌ ▐▓░▌ ▐▓█▌▌ ▐▓░▌  ▐▓░▌ ▐▄█▌▌ ▐▓░▌  █▄█▌▐▓▄▌
        █░░   █▒▓█  ▐░▓█ █▒▓█  ▐░▓█  ▐░▓█ █▓▓  ▄ ▀▀   ▐▓▌ █▀▀▀
        █░▌▐▄ ▀█░█  ▐▒▓░▌▀█░█  ▐▒▓░▌ █▒▓░▌▀░▒█▀   ▄  ▐░▒▌     
        ▐█▌██▌ ▀██▄▄░▒ ▀  ▀██▄▄░▒ ▀▄█░▒ ▀  ▀░ ▄ ▄██▌ █ ░      
         ▀▀█▀     ▀▀▀▀       ▀▀▀▀   ▀▀▀       ▀▀▀▀▀ ▀▀""")
        # compare both persons
        question = ("who has more networth in billion?: ")
        print(question)
        print(f"A = {to_printA}")
        print(r"""              
              
         ▄▄▄█  ▄▄     
        ▐▓█▌▌ ▐▓░▌    
        ▐▒▓█  ▐░▓█    
         █░█  █▒▓▌    
          ▀█▄▐░▒▀     
            ▀█▀       
                                  
                                  
                          ▄▄ ▀▄▄▄ 
                        ▐▄█▌▌ ▐▓░▌
                         ▀░  ▄▄▀▀ 
                         ▄   ▀░▒░▌
                        ▐██▄ ▄ ░▀ 
                         ▀▀▀▀▀    """)
        guess = input(f"B = {to_printB}: ").lower().strip()
        #print("DEBUG:",repr(guess))
        #print(guess)

        # conditional statement
        if guess == "a":
            if compareA["networth"] > compareB["networth"]:
                print("you guessed correctly! \n ")
                score += 1

                oldB = compareB
                compareB = random.choice(data)

                while compareB == compareA or compareB == oldB:
                    compareB = random.choice(data)

            else:
                print("wrong guess! game over!")
                break

        elif guess == "b":
            if compareB["networth"] > compareA["networth"]:
                print("you guessed correctly! \n")
                score += 1

                compareA = compareB
                compareB = random.choice(data)

                while compareB == compareA:
                    compareB = random.choice(data)
            else:
                print("wrong guess! game over!")
                break

        else:
            print("invalid input!")
            break

    print(f"your score is {score}.")

#continue playing
play_again = True
while play_again:
    play_game()
    play_again = input("do you want to play again? y/n: ").lower() == "y"
    print("\n" * 100)

