from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_path = script_dir / "input.txt"

with input_path.open("r", encoding="utf-8") as f:
    raw_data = f.readlines()

inputData = raw_data
map = []

for line in inputData:
    mapRow = []
    for item in line:
        mapRow.append(item=="#")
    map.append(mapRow)


mapWidth=len(map[0])
mapHeight=len(map)

squareCount=0

# check for square of side length n where our tree at x,y is at the top left (check for top right corner, and bottom corners)
# x,y : tree coords
# n : square side length
def checkForStraightSquare(x,y,n):
    if x+n >= mapWidth or y+n >= mapHeight:
        return False
    return map[y][x+n] and map[y+n][x] and map[y+n][x+n]

for x in range(mapWidth):
    for y in range(mapHeight):
        # if tree
        tree = map[y][x]
        if tree:
            # iterate over item of the same row
            # i = size of side
            for i in range(1,mapWidth-x):
                if checkForStraightSquare(x,y,i):
                    squareCount+=1
                

print("Squares : "+ str(squareCount))

rotatedSquareCount=0
def TreeOnCoord(x,y):
            # RETURN FALSE ON OUT OF RANGE
            if x < 0 or x >= mapWidth or y < 0 or y >= mapHeight:
                return False
            return map[y][x]

for x in range(mapWidth):
    for y in range(mapHeight):
        tree = TreeOnCoord(x,y)
        # check for tree on current coords (this will be our top left corner)
        if tree:
            for xOffset in range(1,mapWidth-x):
                for yOffset in range(0,mapHeight-y):
                    offSettedTree=TreeOnCoord(x+xOffset,y+yOffset)
                    # check for tree on offsetted coord (top right)
                    if offSettedTree:
                        # check for bottom left corner offset(x,y) => offset (-y,x)
                        if TreeOnCoord(x-yOffset,y+xOffset):
                            # check for bottom right corner
                            if TreeOnCoord(x+xOffset-yOffset,y+yOffset+xOffset):
                                rotatedSquareCount+=1


print("Rotated squares : " + str(rotatedSquareCount))

altRotatedSquareCount=0

for x in range(mapWidth):
    for y in range(mapHeight):
        tree = map[y][x]
        # tree at x,y = top left corner of our square
        if tree:
            # i = rotation offset
            for i in range(0,x):
                # n = square side length ()
                for n in range(1,mapWidth-x+i):
                    try:
                        # check for top right corner, bottom left corner, bottom right corner   
                        if map[y-i][x+n] and map[y+n][x+i] and map[y+n+i][x+n]:
                            altRotatedSquareCount+=1
                    except:
                        continue



            
# alternative method has 5 fake positive (duplicates ?)
print("Rotated squares (alternative method) : "+ str(altRotatedSquareCount))
