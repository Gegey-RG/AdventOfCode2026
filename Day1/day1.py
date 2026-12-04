input = open("input.txt")

idDict = {}

for id in input:
    id = id.strip()
    if id in idDict:
        idDict[id]+=1
    else:
        idDict[id] = 1


sortedIds= sorted(idDict,key=lambda x: idDict[x])


top3Ids = sortedIds[-3:]
bottom3Ids = sortedIds[:3]

topRes = 1

for id in top3Ids:
    topRes *= int(id)

botRes = 1
for id in bottom3Ids:
    botRes *= int(id)


print(topRes)
print(botRes)