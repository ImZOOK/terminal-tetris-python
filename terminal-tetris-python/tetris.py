import numpy as np
import time
import curses

def main(stdscr):
    stdscr.clear() 

    #Matrix xD
    
    m = np.array([[0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]])
    
    #Figures
    figur0 = [[0, 0, 1, 1], [4, 5, 4, 3]] # s
    figur1 = [[0, 0, 1, 1], [4, 5, 5, 6]] # z
    figur2 = [[0, 0, 0, 0], [4, 5, 6, 7]] # i
    figur3 = [[0, 0, 1, 1], [4, 5, 4, 5]] # 0
    figur4 = [[0, 1, 2, 2], [4, 4, 4, 5]] # l
    figur5 = [[0, 1, 2, 2], [5, 5, 5, 4]] # j
    figur6 = [[0, 0, 0, 1], [3, 4, 5, 4]] # t
    
    
    
    #Rule function
    
    def spawn (coolist):
        matrix[*coolist] = 1
        return '\r'
    
    
    def remove (coolist):
        matrix[*coolist] = 0
        return '\r'
    
    
    def collision (newcoolist):
        return 0 == sum(matrix[*newcoolist])
    
    
    def wallcheck (newcoolist):
        for x in newcoolist[1]:
            if x < 0 or x > 9:
                return False
        return True
    
    
    def bottomcheck (newcoolist):
        for y in newcoolist[0]:
            if y > 19:
                return False
        return True
    
    
    
    def ifrs(coolist):
        def rotate_point(y, x, cy, cx):
            dy, dx = y - cy, x - cx
            return (round(cy - dx), round(cx + dy))
    
        ys = coolist[0]
        xs = coolist[1]
        blocks = list(zip(ys, xs))
    
        cy = (min(ys) + max(ys)) / 2
        cx = (min(xs) + max(xs)) / 2
    
        original = set(blocks)
        rotated = set(blocks)
    
        rotated = {rotate_point(y, x, cy, cx) for y, x in rotated}
        return rotated == original
        
    #Movment functions
    
    def down(coolist):
        remove(coolist)
        newcoolist = [[x + 1 for x in coolist[0]], coolist[1]]
        if wallcheck(newcoolist):
            if bottomcheck(newcoolist):
                if collision(newcoolist):
                    spawn(newcoolist)
                    return newcoolist
                else:
                    spawn(coolist)
                    newcoolist = figur2   #randome figure
                    rightcomp, leftcomp = 0, 0 
                    spawn(newcoolist)
                    return newcoolist
            else:
                spawn(coolist)
                newcoolist = figur2   #randome figure
                rightcomp, leftcomp = 0, 0 
                spawn(newcoolist)
                return newcoolist
        else:
            return coolist
    
    
    #Add all checker for "left" and "right"
    
    def left(coolist):
        remove(coolist)
        newcoolist = [coolist[0], [x - 1 for x in coolist[1]]]
        if wallcheck(newcoolist) and collision(newcoolist):
            spawn(newcoolist)
            return newcoolist
        else:
            spawn(coolist)
            return coolist
    
    
    
    def right(coolist):
        remove(coolist)
        newcoolist = [coolist[0], [x + 1 for x in coolist[1]]]
        if wallcheck(newcoolist) and collision(newcoolist):
            spawn(newcoolist)
            return newcoolist
        else:
            spawn(coolist)
            return coolist
    
    
    #Add function left and right rotate of figure ***
    
    #Compensations:
    
    leftcomp = 0
    rightcomp = 0
    
    def leftrotate(coolist, compens):
        if ifrs(coolist):
            return coolist, compens
        newcoolist = [[],[]]
        remove(coolist)
        cy = int((max(coolist[0]) + min(coolist[0])) / 2)
        cx = int((max(coolist[1]) + min(coolist[1])) / 2)
        for i in range(len(coolist[1])):
            newcoolist[0].append(cy + (coolist[1][i] - cx))
            newcoolist[1].append(cx - (coolist[0][i] - cy))
        if compens == 1:
            newcoolist = [newcoolist[0], [x + 1 for x in newcoolist[1]]]
            compens = 0
        else:
            compens = 1
        if wallcheck(newcoolist):
            if bottomcheck(newcoolist):
                if collision(newcoolist):
                    spawn(newcoolist)
                    return newcoolist, compens
                else:
                    spawn(coolist)
                    return coolist, compens
            else:
                spawn(coolist)
                return (coolist, compens)
        else:
            return (coolist, compens)
    
    
    
    def rightrotate(coolist, compens):
        if ifrs(coolist):
            return coolist, compens
        newcoolist = [[],[]]
        remove(coolist)
        cy = int((max(coolist[0]) + min(coolist[0])) / 2)
        cx = int((max(coolist[1]) + min(coolist[1])) / 2)
        for i in range(len(coolist[1])):
            newcoolist[0].append(cy - (coolist[1][i] - cx))
            newcoolist[1].append(cx + (coolist[0][i] - cy))
        if compens == 1:
            newcoolist = [[x + 1 for x in newcoolist[0]], newcoolist[1]]
            compens = 0
        else:
            compens = 1
        if wallcheck(newcoolist):
            if bottomcheck(newcoolist):
                if collision(newcoolist):
                    spawn(newcoolist)
                    return (newcoolist, compens)
                else:
                    spawn(coolist)
                    return (coolist, compens)
            else:
                spawn(coolist)
                return (coolist, compens)
        else:
            return (coolist, compens)
    
    
    #Test section
    matrix = m
    nowinmove = figur4
    nowinmove = down(nowinmove)
    nowinmove = down(nowinmove)
    nowinmove = down(nowinmove)
    nowinmove = down(nowinmove)
    
    """timespeed = 0.5
    cor = 55
    print(matrix)
    for i in range(cor):
        time.sleep(timespeed)
        nowinmove, leftcomp = leftrotate(nowinmove, leftcomp)
        nowinmove = down(nowinmove)
        print(matrix)"""
    
    while True:
        key = stdscr.getch()
        if key == 260:
            nowinmove = left(nowinmove)
            for i in range(19):
                stdscr.addstr(i, 0, str(matrix[i, :]))

        if key == 258:
            nowinmove = down(nowinmove)
            for i in range(19):
                stdscr.addstr(i, 0, str(matrix[i, :]))

        if key == 261:
            nowinmove = right(nowinmove)
            for i in range(19):
                stdscr.addstr(i, 0, str(matrix[i, :]))
        stdscr.refresh()
    
curses.wrapper(main)







'''print(matrix)
print(spawn(nowinmove))
print(matrix)
nowinmove = down(nowinmove)     
print(matrix)
        

print(matrix)
print(matrix[19, :])
print(matrix[:, 9])'''
