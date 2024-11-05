import shutil

# # 1
# with open("text1.txt", "w") as file:
#   file.write("Bonjour Mes Amis")


# # 2
# with open("text2.txt", "w") as file:
#   for _ in range(100):
#     file.write("Bonjour Mes Amis\n")

# # 3
# with open("text2.txt", "r") as file:
#   print(file.read())

# # 4
# with open("Table_de_multiplication.txt", "w") as file:
#   for i in range(1,11):
#     file.write(f"La table de multiplication de {i:02d}\n")
#     for j in range(1,11):
#       file.write(f"{i:02d} x {j:02d} = {i*j}\n")
#     file.write("\n")


# # Activite 2
# # 1
# shutil.move("D:\GitHub\Study\python-advanced\Atelier-5\\test.txt", "D:\GitHub\Study\python-advanced\Atelier-5\dst")

# 2. a
def countMots(text: str, sep=" "):
  return len(text.split(sep=sep))

# 2. b
def createFile(nom):
  f = open(nom, "w")
  f.close()

# 2. c
def addToFile(nom, lines):
  with open(nom, 'a') as file:
    for line in lines:
      file.write(line + "\n")

# 2. d
def printFile(nom):
  with open(nom, "r") as file:
    print(file.read())

# 2. e
def fileProperties(nom):
  with open(nom, "r") as file:
    content = file.read()
    size = charCount = len(content)
    wordsCount = len(content.split(" "))
    linesCount = len(content.splitlines())
    
    print("Number of char:", charCount)
    print("Number of words:", wordsCount)
    print("Number of lines:", linesCount)
    print("Taille de file:", size)

fileProperties("text1.txt")

# 2. f
choix = -1
while choix < 1 or choix > 6:
  choix = int(input("What you wanna do?\n 1-Count Words, 2-Create File, 3-Add Lines To File, 4-Print File, 5-File Properties"))

match choix:
  case 1:
    text = input("Text:")
    sep = input("Word Seperator:")
    print(f"There are {countMots(text,sep)} words!")
  case 2:
    fileName = input("File to be created:")
    createFile(fileName)
  case 3:
    fileName = input("File to add lines To:")
    lines = []
    buff = input("Line you want to add?")
    while buff != "":
      lines.append(buff)
      buff = input("Line you want to add?")
    addToFile(fileName, lines)
  case 4:
    fileName = input("File you want to print:")
    printFile(fileName)
  case 5:
    fileName = input("File to get Properties:")
    fileProperties(fileName)

# Activite 3
