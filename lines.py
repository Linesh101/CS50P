import sys

def main():

    cla_check()
    file_check(sys.argv[1])
    lines=0

    with open(f"{sys.argv[1]}") as file:
        for line in file:
            if line.lstrip().startswith("#") or  line.strip()=="":
                pass
            else:
                lines=lines+1
    print(lines)

def cla_check():
    if len(sys.argv)<2:
        sys.exit("Too few command line arguments!")
    elif len(sys.argv)>2:
        sys.exit("Too many command line arguments!")
    if not sys.argv[1].endswith(".py"):
        sys.exit("Not a valid python file!")

def file_check(filename):
    try:
        with open(filename) as file:
            pass
    except FileNotFoundError:
        sys.exit("File not found")


if __name__=="__main__":
    main()