with open("input.txt", "r", encoding="utf-8") as fin:
    max9 = -1
    max10 = -1
    max11 = -1
    for line in fin:
        parts = line.split()
        school_class = int(parts[-2]) 
        score = int(parts[-1])         
        if school_class == 9:
            max9 = max(max9, score)
        elif school_class == 10:
            max10 = max(max10, score)
        elif school_class == 11:
            max11 = max(max11, score)
with open("output.txt", "w", encoding="utf-8") as fout:
    fout.write(f"{max9} {max10} {max11}")
