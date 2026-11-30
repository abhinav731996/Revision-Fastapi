# Q1. File Handling
# employees.txt file create karo.
# - 5 employee names write karo.
# - File read karke print karo.
# - Append mode use karke ek aur employee add karo.
# - Dobara file read karo.


with open("employee.txt", "w") as file:
    file.write("Abhinav \n")
    file.write("Dinesh \n")
    file.write("Kaushik \n")
    file.write("Sakir \n")
    file.write("Vikash \n")

with open("employee.txt", "r") as file:
    data = file.read()
    print(data)

with open("employee.txt", "a") as file:
    file.write("Taif")

with open("employee.txt", "r") as file:
    data = file.read()
    print(data)

