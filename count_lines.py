with open("story.txt", "r") as file:
    count = 0
    for line in file:
        if line[0] != "T":
            count += 1

print("Lines not starting with 'T':", count)
