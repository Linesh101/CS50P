import string
def main():
    inp=input("Word:")
    print(shorten(inp))
def shorten(word):
    lst=[]
    for letter in word:
        if letter not in ["a","e","i","o","u","A","E","I","O","U"] :
            lst.append(letter)
    short_word="".join(lst)
    return short_word
    



if __name__=="__main__":
    main()