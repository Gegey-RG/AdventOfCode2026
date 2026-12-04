from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_path = script_dir / "input.txt"

with input_path.open("r", encoding="utf-8") as f:
    raw_data = f.readlines()

inputData = raw_data

idDict = {}

for id in inputData:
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