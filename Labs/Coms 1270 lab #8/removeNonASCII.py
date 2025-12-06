

def readFile(filename):
    with open(filename,'r', encoding = 'utf-8')  as f:
        string = f.read()
    return string 

def removeNonASCII(original):
    clean = ''
    for char in original: 
        if ord(char) < 128: 
            clean += char 
    return clean 

def write_clean_file(original_filename,clean_text):
    new_filename = original_filename.replace(".txt","") + "_clean.txt"
    with open(new_filename,"w",encoding="utf-8") as file: 
         file.write(clean_text)
    print(f"Finished! Clean file is saved as {new_filename}")
#How to open file: 
# with open ('testFile.txt','r',encoding='otf_8') as f:
# content = f.read()
# fileName = 'testFile.txt'
# with open(fileName,'r', encoding = 'utf-8')  as f:
#           string = f.read

# print(string)


def main():
      filename = input("Enter the file name: ")
      x = readFile(filename)
      y = removeNonASCII(x)
      print(y)
      write_clean_file(filename,y)


# with open(fileName+'cleaned.txt,'w',encoidng='utf-8'):
#           f.write (cleanContent)


if __name__ == "__main__":
     main()