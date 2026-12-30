import string
def main():
    inp=input("Vanity plate: ")
    check=is_valid(inp)
    if check==True:
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if s[:2].isalpha():
        check_1=True
    else:
        check_1=False
    if 2<=len(s)<=6:
        check_2=True
    else:
        check_2=False

    check_3=True

    for i in range(len(s)):
        if s[i].isdigit():
            if s[i]=="0":
                check_3=False
                break
            else:
                for letter in s[i:]:
                    if letter.isalpha():
                        check_3=False
                        break
                    else:
                        check_3=True
                break
    
    for letter in s:
        if letter in string.punctuation or letter.isspace():
            check_4=False
            break
        else:
            check_4=True
    return (check_1 and check_2 and check_3 and check_4)


if __name__ == "__main__":
    main()