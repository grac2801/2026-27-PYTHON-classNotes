# ogracias
# 10:50:00 AM
# TOPIC: Lists as parameters


# imports




# functions
def printIndexes(gr):
    for i in range(len(gr)):
        print(i)

def printValues(gr):
    for i in range(len(gr)):
        print(gr[i])

def increaseTenPercent(gr):
    for i in range(len(gr)):
        gr[i] = gr[i] * 1.1 
    integerList(gr)
    letterGrade(gr)
    return gr
    
def letterGrade(gr):
    for i in range(len(gr)):
        if gr[i] >= 90:
            gr[i] = 'A' 
        elif gr[i] >= 80:
            gr[i] = 'B'   
        elif gr[i] >= 70:
            gr[i] = 'C'   
        elif gr[i] >= 60:
            gr[i] = 'D' 
        else:
            gr[i] = 'F'
    return gr  
    
def integerList(gr):
    for i in range(len(gr)):
        gr[i] = int(gr[i])
    return gr

if __name__ == '__main__':
    grades = [48, 55, 62, 65, 7]
    printIndexes(grades)
    # print my values inside the list
    printValues(grades)
    
    # Increase grades by adding 5 points
    grades = increaseTenPercent(grades)
    print(grades)
    
    
    
    
    
    
    
    
    