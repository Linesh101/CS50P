def main():
    while True:
        inp=input("Fraction: ")
        temp=inp.split("/")
        if len(temp)!=2:
            continue
        if not temp[0].isdigit() or not temp[1].isdigit():
            continue
        try:
            a=convert(inp)
        except (ValueError,ZeroDivisionError):
            continue
        break
    b=gauge(a)
    print(b)

def convert(fraction):
    lst=fraction.split("/")
    x=int(lst[0])
    y=int(lst[1])
    if y==0:
        raise ZeroDivisionError
    if x>y:
        raise ValueError


    return (round((x*100)/y))

def gauge(percentage):
    if percentage<=1:
        return "E"
    elif percentage>=99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()