from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_path = script_dir / "input.txt"

with input_path.open("r", encoding="utf-8") as f:
    raw_data = f.read()

inputString = raw_data.strip()


order = ["r","o","y","g","b","v"]

# part Two optimized instructions

# WARNING CURSED SOLUTION

newInstructions=""
for i in range(0, -len(order), -1):
    color = order[i]
    for y in range(inputString.count(color)):
        newInstructions+=color

# Distance

def distance(instructionList):
    i = 0
    indexAmOn=0
    dist=0
    while i < len(instructionList):
        colorToGo=instructionList[i]
        indexToGo=order.index(colorToGo)
        if indexAmOn == indexToGo:
            dist+= len(order)
        elif indexAmOn < indexToGo:
            dist+= indexToGo - indexAmOn
        elif indexAmOn > indexToGo:
            dist+= len(order) - indexAmOn + indexToGo
        indexAmOn = indexToGo
        i+=1

    return dist

print("Distance instructions")
print(distance(inputString))
print("Distance optimized")
print(distance(newInstructions))
