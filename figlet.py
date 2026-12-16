import sys,random
from pyfiglet import Figlet

figlet = Figlet()

inp=input("Input: ")

fonts=figlet.getFonts()

if len(sys.argv)==3 and ((sys.argv[1]=="-f") or (sys.argv[1]=="--font")) and (sys.argv[2] in fonts):
    figlet.setFont(font=sys.argv[2])
    print(figlet.renderText(inp))
elif len(sys.argv)==1:
    rand=random.choice(fonts)
    figlet.setFont(font=rand)
    print(figlet.renderText(inp))
else:
    sys.exit("invalid")