import os

#dir = input("Input the starting direcotory")

#print(os.listdir(os.getcwd()))

#print(os.getcwd())
print(f"files which are over 50 bytes in {os.getcwd()} are: ")
for root, dirs, files in os.walk(os.getcwd()):
    
    
    for file in files:
        file_size = os.path.getsize(os.path.join(root , file))
        if file_size > 50:
            print(f"{file} the size for this file is: {file_size} bytes")