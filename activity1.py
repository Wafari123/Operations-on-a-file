# open file in read mode 
file = open ('Codingal.txt', 'r')
print (file.read())
file.close()

# open file and read it beggining it characters
file = open ('Codingal.txt', 'r')
print("read in parts")
print(file.read(8))
file.close()

# append your name and age in the file
file = open ('Codingal.txt', 'a')
file.write("My name is Wafari and i am 16 years old.")
file.close()
