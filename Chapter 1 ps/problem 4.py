import os

# Specify the directory
directory = "/ Python Course"

# Print the contents of the directory
contents = os.listdir(directory)

for item in contents:
    print(item)
