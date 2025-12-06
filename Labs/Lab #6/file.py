
#V4
#for c in string
#res = c + res


#V5
#while i < 10:
    #res += str[i]
    #code
    #i += 1

#print(f"length of our string is {length}")
#for i in range(length-1,-1,-1):
    #print(string[i])



#palindromeCheck

#st = "abcd"
#s = 0 
#e  = len(string)-1
#while s<e:
    #print(string[s]), (string[e])
    #s +=1
    #e-= 1

def applyRules(lhch):
    rhstr = ""
    if lhch == 'A':
        rhstr = 'B'
    elif lhch == 'B':
        rhstr = 'AB'
    else: 
        rhstr = lhch
    return rhstr

def processString(oldStr):
    newstr = ""
    for ch in oldStr: 
        newstr = newstr + applyRules(ch)
    return newstr 

def createLSystem(numIters, axiom):
    startString = axiom
    endString = ""
    for i in range(numIters):
        endString = processString(startString)
        startString = endString
    return endString

print(createLSystem(4,"A"))