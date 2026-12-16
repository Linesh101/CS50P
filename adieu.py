import inflect,sys
p=inflect.engine()
names=[]

while True:
    try:
        inp=input("Name: ")
        names.append(inp)
    except EOFError:
        break

print(f"Adieu, adieu, to {p.join(names)} ")