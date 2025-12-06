#Brooke Dotterweich Lab #8    11/5/2025


def outputAnalysis(count,title):
    keys = list(count.keys())
    keys.sort()

    with open (f'{title}_Analysis.txt','w') as file: 
        for word in keys: 
            file.write(word + " " + str(count[word]))
            file.write('\n')

def main():
    # title = input("Please enter title: ")
    # countDict = analyzeBook(title)
    # x = outputAnalysis(countDict,"book")
    # print(x)
    count = {}
    with open('book_clean.txt','r', encoding = 'utf-8') as f:
        for line in f: 
            for word in line.split():
                word = word.replace('_','').replace('"','').replace(',','').replace('.','')
                word = word.replace('-','').replace('?','').replace('!','').replace("'","")
                word = word.replace('(','').replace(')','').replace(':','').replace('[','')
                word = word.replace(']','').replace(';','')
                word = word.lower()
                if word.isalpha():
                    if word in count: 
                        count[word] = count[word] + 1
                    else:
                        count[word] = 1
        print(count) 
        outputAnalysis(count,"book")



if __name__ == "__main__":
    main()