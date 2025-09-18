"""44-141 Computor Programming 1
Author: Peyton Hume
Date: 4-9-25
Description: create a program that utilizes functions encrypt and decrypt information"""
"""I pledge that I have completed the programming assignment independently.
I have not copied the code from a student or any source.
I have not given my code to any other student and will not share this code
with anyone under any circumstances."""

#define functions
def encrypt():
    #print file
    openFile = input("Enter file to encrypt: ")
    readFile = open(openFile, "r")
    #write file
    openFile = input("Enter output file: ")
    writeFile = open(openFile, "w")
    #read file and make list
    #set variables
    count = 0
    encryptedList = []
    for character in readFile:
        chrList = list(character)
        for index in chrList:
            encryptedList.append(str(ord(index) - count))
            count +=1
        #change list to string
        encryptedString = ".".join(encryptedList)
    writeFile.write(encryptedString)
    print("Encrypted passwords wrote to", openFile)
    #close files
    readFile.close()
    writeFile.close()
        
def decrypt():
    #print file
    openFile = input("Enter file to decrypt: ")
    readFile = open(openFile, "r")
    #write file
    openFile = input("Enter output file: ")
    writeFile = open(openFile, "w")
    #read file and set variables
    count = 0
    decryptedList = []
    for character in readFile:
        chrList = character.split(".")
        for index in chrList:
            decryptedList.append(str(chr(int(index)+ count)))
            count += 1
        #change list to string
        decryptedString = "".join(decryptedList)
    writeFile.write(decryptedString)
    print("Decrypted passwords wrote to",openFile)
    #close files
    readFile.close()
    writeFile.close()
        
#main
print("Welcome to the password encryption program!\nOptions:")
#menu
print("< e for encryption >\n< d for decryption >\n< q to exit >")
#priming read
userInput = input("Select an option: ")
while(userInput != "q"):
    #encrypt
    if(userInput == "e"):
        encrypt()
        print("Options:\n< e for encryption >\n< d for decryption >\n< q to exit >")
        userInput = input("Select an option: ")
    #decrypt
    elif(userInput == "d"):
        decrypt()
        print("Options:\n< e for encryption >\n< d for decryption >\n< q to exit >")
        userInput = input("Select an option: ")
        
#final print
print("Thank you for using our program!")