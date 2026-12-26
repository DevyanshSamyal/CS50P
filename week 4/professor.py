import random as r


def main():
    level=get_level()
    
    #print(f"{x} + {y} = {x+y}")
    score=0
    
    for _ in range(10): 
        x=generate_integer(level)
        y=generate_integer(level)
        result=solve(x,y)

        if result == (x+y):
            score+=1

    print(f"Score: {score}")

def get_level():
    while True:
        try:
            level=int(input("Level: ").strip())
        except ValueError:
            continue

        if level in [1,2,3]:
            return level
        else:
            continue


def generate_integer(level):
    if level == 1:
        return r.randint(0,9)
    elif level == 2:
        return r.randint(10,99)
    elif level == 3:
        return r.randint(100,999)


def solve(x,y):
    for _ in range(3):
        try:
            add=int(input(f"{x} + {y} = ").strip())
        except ValueError:
            continue

        if add != (x+y):
            print("EEE")
        else:
            return add

    print(f"{x} + {y} = {x+y}")

if __name__ == "__main__":
    main()