history = [] 
ops = {"add": 0, "sub": 0, "mul": 0, "div": 0}

def calc(a, b, op):
    if op == '+':
        ops["add"] += 1
        return a + b 
    elif op == '-':
        ops["sub"] += 1
        return a - b 
    elif op == '*':
        ops["mul"] += 1
        return a * b 
    elif op == '/':
        if b != 0:
            ops["div"] += 1
            return a / b
        else:
            return "Error (Div by 0)"
    return "Invalid Operator"

# The main program loop must be unindented (at the margin)
while True:
    print("\n1.Calc 2.History 3.Analysis 4.Exit") 
    ch = input("Choice: ")

    if ch == '4': 
        print("Exiting...")
        break
    
    if ch == '1':
        try:
            a = float(input("A: "))
            b = float(input("B: "))
            op = input("Op (+, -, *, /): ") 
            r = calc(a, b, op) 
            print("Result:", r)
            history.append(f"{a} {op} {b} = {r}")
        except ValueError:
            print("Invalid input! Please enter numbers.")

    elif ch == '2':
        print("\n--- Transaction History ---")
        for h in history: 
            print(h)

    elif ch == '3':
        print("\n--- Operation Analysis ---")
        for k, v in ops.items(): 
            print(f"{k.capitalize()} used {v} times")
            
    else:
        print("Invalid Choice")
