found = False
with open("input.txt", "r", encoding="utf-8") as f:
    while True:
        ch = f.read(1)
        if not ch:      
            break
        if ch == 'n':
            found = True 
with open("output.txt", "w", encoding="utf-8") as f:
    if found:
        f.write("YES")
    else:
        f.write("NO")
