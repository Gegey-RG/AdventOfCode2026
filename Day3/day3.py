

import collections


def verifyDuplicates(s1,s2,s3,s4):
    result = [(s1,s2,s3,s4),
              (s1,s2,s4,s3),
              (s1,s3,s2,s4),
              (s1,s3,s4,s2),
              (s1,s4,s3,s2),
              (s1,s4,s2,s3),

              (s2,s1,s3,s4),
              (s2,s1,s4,s3),
              (s2,s3,s1,s4),
              (s2,s3,s4,s1),
              (s2,s4,s1,s3),
              (s2,s4,s3,s1),

              (s3,s1,s2,s4),
              (s3,s1,s4,s2),
              (s3,s2,s1,s4),
              (s3,s2,s4,s1),
              (s3,s4,s1,s2),
              (s3,s4,s2,s1),

              (s4,s1,s3,s4),
              (s4,s1,s4,s3),
              (s4,s2,s1,s3),
              (s4,s2,s3,s1),
              (s4,s3,s1,s2),
              (s4,s3,s2,s1)]
    return result

foret = open("j3.txt")

carte = []

for line in foret:
    line = line.replace("\n","")
    mapRow = []
    for j in line:
        mapRow.append(j)
    carte.append(mapRow[:])




test = [["#",".","#",".","#"],
        [".",".",".",".",".",],
        ["#",".","#",".","#"],
        [".",".",".",".",".",],
        ["#",".","#",".","#"]]

test2 = [[".","#",".",".","."],
        [".",".",".",".","#",],
        [".",".",".",".","."],
        ["#",".",".",".",".",],
        [".",".",".","#","."]]

test3 = [[".",".","#",".",".",".","."],
         [".",".",".",".","#",".","."],
         [".","#",".",".",".",".","#"],
         [".",".",".","#",".",".","."],
         ["#",".",".",".",".","#","."],
         [".",".","#",".",".",".","."],
         [".",".",".",".","#",".","."]]

# 2,0
# 4,1
# x-(ny-y), y+(nx-x)
# (x-(ny-y))+(nx-x), y+(nx-x)+(ny-y)

# 1,4
# 2,6
#  = x+(ny-y), y-(nx-x)
#  = x+(ny-y)+(nx-x), (y-(nx-x))+(ny-y)




def checkSquare(x,y,map):
    carre = []
    for i in range(x+1, len(map)):
        if map[i][y] == "#":
            if (y+(i-x)) < len(map) and map[x][y+(i-x)] == "#":
                if (y+(i-x)) < len(map) and map[i][y+(i-x)] == "#":
                    tmp = ((x,y), (i,y), (x,y+(i-x)), (i,y+(i-x)))
                    carre.append(tmp)
    return carre

def checkSquareAngle(x,y,map):
    carre = []
    for nx in range(x+1, len(map)):
            for ny in range(len(map)):
                if map[nx][ny] == "#":
                    if x+(ny-y) < len(map) and y-(nx-x) < len(map) and x+(ny-y) >= 0 and y-(nx-x) >= 0:
                        if map[x+(ny-y)][y-(nx-x)] == "#":
                            if x+(ny-y)+(nx-x) < len(map) and (y-(nx-x))+(ny-y) < len(map) and (y-(nx-x))+(ny-y) >= 0 and x+(ny-y)+(nx-x) >= 0 :
                                if map[x+(ny-y)+(nx-x)][(y-(nx-x))+(ny-y)] == "#":
                                    tmp = ((x,y), (nx,ny), (x+(ny-y), y-(nx-x)), (x+(ny-y)+(nx-x), (y-(nx-x))+(ny-y)))
                                    carre.append(tmp)
    return carre



def countSquares(map):
    squares = 0
    calculSquare = []
    for x in range(len(map)):
        for y in range(len(map)):
            if map[x][y] == "#":
                calculSquare = calculSquare + checkSquareAngle(x,y,map)
                calculSquare = calculSquare + checkSquare(x,y,map)
    
    for i in calculSquare:
        if i in verifyDuplicates(i[0],i[1],i[2],i[3]):
            calculSquare.remove(i)
    squares += len(calculSquare)
    return squares

print(countSquares(carte))





