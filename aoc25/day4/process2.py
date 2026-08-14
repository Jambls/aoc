rows = []
with open("input.txt") as f:
    for line in f:
        rows.append(list(line.strip()))

def check_row(row, pos):
    total = 0
    if pos > 0:
        if row[pos-1]  in "@A":
            total += 1
    if row[pos]  in "@A":
        total += 1
    if pos < len(row)-1:
        if row[pos+1]  in "@A":
            total += 1
    
    return total


total = 0
rolls = 1
while rolls > 0:
    rolls = 0
    for i, row in enumerate(rows):
        for j, elt in enumerate(row):
            if elt  == '@':
                neighbors = 0
                if i > 0:
                    neighbors += check_row(rows[i-1], j)
                if i < len(rows)-1:
                    neighbors += check_row(rows[i+1], j)
                if j > 0:
                    if row[j-1]  in "@A":
                        neighbors +=1
                if j < len(row)-1:
                    if row[j+1]  in "@A":
                        neighbors +=1

                if neighbors < 4:
                    total += 1
                    rows[i][j] = 'A'
                    rolls +=1
    # [print(x) for x in rows]
    for i, row in enumerate(rows):
        for j, elt in enumerate(row):
            if elt == 'A':
                rows[i][j] = '.'
print(total)


        
