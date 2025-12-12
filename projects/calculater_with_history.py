HISTORY_FILE = "history.txt"

def show_history():
    file = open(HISTORY_FILE,'r')
    file_lines = file.readline()
    if len(file_lines) == 0:
        print("No History found!")
    else:
        for line in reversed(file_lines):
            print(line.strip())
    file.close()

def clear_history():
    file = open(HISTORY_FILE,'w')
    file.close()
    print("History cleared.")

def save_to_history(equation, result):
    file = open(HISTORY_FILE,'a')
    file.write(equation + "=" + str(result) + "\n")

def calculate(user_input):
    parts= user_input.split()
    if len(parts) != 3:
        print("invalid input. use format: number opreter nuber(e.g 8 + 4)")
        return
    
    num1= float(parts[0])
    num2= float(parts[2])
    oprater= parts[1]

    if oprater == "+":
        result = num1 + num2
    elif oprater == "-":
        result = num1 - num2
    elif oprater == "*":
        result = num1 * num2
    elif oprater == "/":
        if num2 == 0:
            print("zero is not valid")
        result = num1 /num2
    else:
        print("invalid oprater. use only + - * /.")
        return
    
    if int(result) == result:
        result = int(result)
    print("result :",result)
    save_to_history(user_input, result)


def main():
    print ('type clear,history,clear,exit')
    while True:
        user_input =input("enter calculations (* + - /) or command (clear,history,clear,exit) : ")
        if user_input=="exit":
            print("goodbye")
            break
        elif user_input=="history":
            show_history()
        elif user_input=="clear":
            clear_history()
        else:
            calculate(user_input)

main()