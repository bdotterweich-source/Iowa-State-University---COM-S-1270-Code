
import random
# text = 'my lab is easy'
# text.split()#my', 'lab', 'is', 'easy']
# #random.choice(list)


# sentence= 'Letters from white chappel'
# sentenceList = sentence.split()
# print(sentenceList)

# # mapping = {}
# # mapping['name' = 'chappel']
# # print(mapping)

def main():
    string1 = input("Please input a sentence: ")
    words = string1.split()
    string2 = list(set(words))
    wordSwap={}
    for word in string2:
        wordSwap[word] = random.choice(words)
    print("This is your dictonary: ",wordSwap)
    print("/n this is your new sentece")
    newList=[]
    for word in words: 
        newList.append(wordSwap[word])
    print(" ".join(newList))

if __name__ == "__main__":
    main()