def write_data():
    file = open("students.txt", "w")

    file.write("Rishi\n")
    file.write("Bipin\n")
    file.write("shreya\n")

    file.close()
    print("Data written successfully")

def read_data():
    file = open("students.txt", "r")

    data = file.read()
    print(data)

    file.close()

def add_data(name):
    file = open("students.txt", "a")

    file.write(name + "\n")

    file.close()
    print("student added successfully")        


print("Program started")

write_data()
read_data()
add_data("Ayush")
add_data("Yash")
add_data("Rahul")
print("Program finished")
