file = open("Codingal.txt", "r")
print(file.read())
file.close()

file = open("Codingal.txt", "r")
print("\n Read in parts \n")
print(file.read(8))
file.close()

file = open("Codingal.txt", "a")
file.write("Codingal is a great platform to learn coding.")
file.close()
