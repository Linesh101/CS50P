import emoji

inp=input("Input: ")
convert=emoji.emojize(inp,language='alias')
print(f"Output:{convert}")