filename = "output.txt"

# Write user input
data = input("Enter some text to write to the file: ")
with open(filename, "w") as file:
    file.write(data + "\n")

# Append more data
more_data = input("Enter more text to append: ")
with open(filename, "a") as file:
    file.write(more_data + "\n")

# Read and display final content
print("\nFinal content of the file:")
with open(filename, "r") as file:
    print(file.read())
