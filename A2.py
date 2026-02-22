file_read = open("Codingal.txt", "r")
print(file_read.read())
file_read.close()

file_write = open("Codingal.txt", "w")
file_write.write(" File in write mode.")
file_write.write("Codingal is a great platform to learn coding.")
file_write.close()

file_append = open("Codingal.txt", "a")
file_append.write("\n File in append mode.")
file_append.write("Codingal is a great platform to learn coding.")
file_append.close()
