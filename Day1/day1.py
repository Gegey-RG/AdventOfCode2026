
base = open("input.txt")

dico = {}

for i in base:
    if not(i[-1].isnumeric()):
        i = i[:-1]
    if i in dico.keys():
        dico[i] += 1
    else:
        dico[i] = 1


max1 = "225"
max2 = "225"
max3 = "225"
min1 = "225"
min2 = "225"
min3 = "225"
for index in dico.keys():
    if dico[index] > dico[max1]:
        max3 = max2
        max2 = max1
        max1 = index
    elif dico[index] > dico[max2]:
            max3 = max2
            max2 = index
    elif dico[index] > dico[max3]:
            max3 = index
    if dico[index] < dico[min1]:
            min3 = min2
            min2 = min1
            min1 = index
    elif dico[index] < dico[min2]:
            min3 = min2
            min2 = index
    elif dico[index] < dico[min3]:
            min3 = index
    

print(int(max1)*int(max2)*int(max3))
print(int(min1)*int(min2)*int(min3))



