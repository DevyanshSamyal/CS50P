import random 

def main():
    num=number()
    guess(num)

def number():
    while True:
        try:
            number=pos_num("Level: ")
        except ValueError:
            continue
        
        random_num = random.randint(1,number)

        return random_num


def guess(random_num):
    while True:
        try:
            guess=pos_num("Guess: ")
        except ValueError:
            continue

        if guess<random_num:
            print("Too small!")
        elif guess>random_num:
            print("Too large!")
        else:
            print("Just right!")
            break


def pos_num(num):
    while True:
        try:
            integer=int(input(num).strip())     
        except ValueError:
            continue

        if integer>0:
            return integer
        
if __name__ == "__main__":
    main()
