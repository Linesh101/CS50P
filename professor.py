import random


def main():
    lvl=get_level()
    a=[]
    b=[]
    xy=[]
    mistakes=[]
    for i in range(10):
        x=generate_integer(lvl)
        a.append(x)
        y=generate_integer(lvl)
        b.append(y)

    for i in range(10):
        attempts=0
        while (attempts<3):
            try:
                temp=int(input(f"{a[i]}+{b[i]}"))
            except ValueError:
                temp=-1
        if temp==a[i]+b[i]:
            break
        print("EEE")
        attempts=attempts+1
        if attempts==3:
            print(f"{a[i]} + {b[i]} = {a[i] + b[i]}")

            

def get_level():
    while True:
        try:
            temp=int(input("Level:"))
        except ValueError:
            print("Enter a valid level")
            continue
        if (temp in [1,2,3]):
            return temp


def generate_integer(level):
    if level not in [1,2,3]:
        raise ValueError
    if level in [2,3]:
        return random.randint(pow(10,level-1),pow(10,int(level))-1)
    else:
        return random.randint(0,9)

if __name__ == "__main__":
    main()