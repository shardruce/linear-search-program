import gradio as gr
class Student:
    def __init__(self, name, age, num): # Constructor for a Student Object
        self.name = name
        self.num = num
        self.age = age

total_students = [] # List to keep track of each student object.

def create_student(name: str, age : str, num : str):
    for student in total_students:
        if num == student.num: # Goes through a linear search to check if that student number is already used.
            return "Student number already used! This was checked by linearly checking each num attribute of a Student object until a match was found."
    
    if not name or not age or not num: # Handles when the text boxes may be empty.
        return "Please enter all credentials! Try again."
    elif not num.isdigit() or not age.isdigit() or name.isdigit():
        return "Please enter valid information for creating a student!"
    else:
        curr_student = Student(name, age, num) # Creates student object
        total_students.append(curr_student)
        return greet(curr_student)
    
def show_students():
    info = [(student.name, student.num) for student in total_students]
    if len(total_students) > 0:
        return str(info)
    else:
        return "No students present." # Handles when no students are present. 

def clear_students():
    total_students.clear()  
    return "", "", "", "", "", "", None # Clears everything. 

def greet(student : Student):
    return "Yay! Valid Student! Welcome " + student.name + "!"

def find_student(num : str):
    # Linearly searches each student until that student is found. 
    for student in total_students:
        if student.num == num: 
            return "Student Found: " + student.name + " Look below to see how this algorithm was done!", "anim.gif"
    return "No student found! Try again." # Handles when no student number inputted is found. 


with gr.Blocks() as interface:
    # Basic initalization for the buttons, textboxs, and custom HTML code. 
    title = gr.HTML("<center><h1>Linear Search Program</h1></center>")
    name = gr.Textbox(label = "Name: ")
    age = gr.Textbox(label = "Age: ")
    num = gr.Textbox(label = "Student Number: ")
    result = gr.Textbox(label ="Student Info: ")
    amount = gr.Textbox(label = "Total count of students: ")
    search = gr.Textbox(label = "Student Num -> Name: ")
    create_button = gr.Button("Create Student!")
    show_button = gr.Button("Show all Students!")
    clear_button = gr.Button("Clear all students!")
    find_button = gr.Button("Find Student!")
    gif_display = gr.Image() 

    # Below are button click initializations, to determine what the parameters and the specified buttons. 
    create_button.click(
        fn = create_student,
        inputs = [name, age, num],
        outputs= result
    )

    show_button.click(
        fn = show_students,
        inputs = None, 
        outputs = amount
    )

    clear_button.click(
        fn = clear_students,
        inputs = None,
        outputs=[name, age, num, result, amount, search, gif_display]
    )

    find_button.click(
        fn = find_student,
        inputs = search,
        outputs = [search, gif_display]
    )
    
interface.launch()
