from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

quiz_data = [
    # ✅ Variables & Data Types
    {"question": "1. Which of the following is a valid variable name in Python?", "options": ["1num", "num1", "num-1", "num 1"], "answer": "num1"},
    {"question": "2. What is the output of type(10)?", "options": ["<class 'str'>", "<class 'float'>", "<class 'int'>", "<class 'bool'>"], "answer": "<class 'int'>"},
    {"question": "3. Which symbol is used for assignment in Python?", "options": ["-", "=", "==", ":"], "answer": "="},
    {"question": "4. What is the output of x = 5; y = 2; print(x / y)?", "options": ["2", "2.5", "2.0", "3"], "answer": "2.5"},
    {"question": "5. What is the output of x = '5'; print(type(x))?", "options": ["<class 'int'>", "<class 'str'>", "<class 'float'>", "<class 'bool'>"], "answer": "<class 'str'>"},
    {"question": "6. Which function is used to find the data type of a variable?", "options": ["datatype()", "typeof()", "type()", "gettype()"], "answer": "type()"},
    {"question": "7. Which of these is not a valid variable name?", "options": ["_value", "value1", "1value", "value_1"], "answer": "1value"},
    {"question": "8. Which keyword is used to declare a variable?", "options": ["let", "var", "declare", "No keyword is used"], "answer": "No keyword is used"},

    # ✅ Input Statement
    {"question": "9. Which function is used to take input from user?", "options": ["input()", "get()", "scan()", "read()"], "answer": "input()"},
    {"question": "10. What is the data type of input() function by default?", "options": ["int", "float", "string", "bool"], "answer": "string"},
    {"question": "11. How to take integer input from user?", "options": ["int(input())", "input(int())", "get(int)", "read(int)"], "answer": "int(input())"},
    {"question": "12. What will print(input('Enter:')) do?", "options": ["Take input", "Print input", "Both take and print", "Error"], "answer": "Both take and print"},
    {"question": "13. What function prints output to the screen?", "options": ["write()", "echo()", "print()", "show()"], "answer": "print()"},

    # ✅ Conditional Statements
    {"question": "14. Which keyword is used for condition in Python?", "options": ["if", "for", "switch", "case"], "answer": "if"},
    {"question": "15. What is correct syntax for if statement?", "options": ["if x > 5", "if (x > 5)", "if x > 5:", "if: x > 5"], "answer": "if x > 5:"},
    {"question": "16. Which keyword is used for else condition?", "options": ["otherwise", "else", "default", "elif"], "answer": "else"},
    {"question": "17. What does elif mean?", "options": ["Else If", "Else Loop", "Else in Function", "End If"], "answer": "Else If"},
    {"question": "18. What is indentation used for in Python?", "options": ["Loops", "Functions", "Code blocks", "Strings"], "answer": "Code blocks"},
    {"question": "19. Can we write if condition without else?", "options": ["Yes", "No", "Only inside function", "Only inside loop"], "answer": "Yes"},
    {"question": "20. What will happen if indentation is wrong?", "options": ["Ignored", "Warning", "IndentationError", "SyntaxError"], "answer": "IndentationError"},

    # ✅ Loops
    {"question": "21. Which loop runs a block repeatedly?", "options": ["for", "if", "switch", "break"], "answer": "for"},
    {"question": "22. What is the output of for i in range(3): print(i)?", "options": ["0 1 2", "1 2 3", "0 1 2 3", "Error"], "answer": "0 1 2"},
    {"question": "23. range(5) gives values from:", "options": ["0 to 5", "1 to 5", "0 to 4", "1 to 4"], "answer": "0 to 4"},
    {"question": "24. Which loop checks condition first?", "options": ["for", "while", "do-while", "both"], "answer": "while"},
    {"question": "25. Which keyword is used to exit loop early?", "options": ["stop", "end", "break", "exit"], "answer": "break"},
    {"question": "26. Which keyword skips current iteration?", "options": ["skip", "next", "continue", "ignore"], "answer": "continue"},
    {"question": "27. Which function gives sequence of numbers?", "options": ["list()", "range()", "numbers()", "seq()"], "answer": "range()"},
    {"question": "28. What is infinite loop?", "options": ["Loop runs once", "Loop never stops", "Loop stops early", "None"], "answer": "Loop never stops"},
    {"question": "29. How many times will while False run?", "options": ["0", "1", "Infinite", "Until break"], "answer": "0"},
    {"question": "30. What is output of sum(range(4))?", "options": ["6", "10", "4", "3"], "answer": "6"},

    # ✅ Lists
    {"question": "31. Which of these is a list?", "options": ["{1,2,3}", "(1,2,3)", "[1,2,3]", "<1,2,3>"], "answer": "[1,2,3]"},
    {"question": "32. How to access first element of list x?", "options": ["x(0)", "x[0]", "x{0}", "x<0>"], "answer": "x[0]"},
    {"question": "33. How to add element to list?", "options": ["x.add()", "x.append()", "x.push()", "x.insert()"], "answer": "x.append()"},
    {"question": "34. How to remove last element from list?", "options": ["x.pop()", "x.delete()", "x.remove()", "x.clear()"], "answer": "x.pop()"},
    {"question": "35. What is output of len([10,20,30])?", "options": ["2", "3", "4", "Error"], "answer": "3"},
    {"question": "36. What is the index of last element in list of 5 items?", "options": ["4", "5", "6", "3"], "answer": "4"},
    {"question": "37. How to sort list x?", "options": ["x.sort()", "sort(x)", "x.sorted()", "sorted(x)"], "answer": "x.sort()"},
    {"question": "38. How to reverse a list?", "options": ["x.reverse()", "reverse(x)", "x.reversed()", "x[::-1]"], "answer": "x.reverse()"},

    # ✅ Dictionaries
    {"question": "39. Which of these is a dictionary?", "options": ["[1,2,3]", "{'a':1, 'b':2}", "(1,2,3)", "None"], "answer": "{'a':1, 'b':2}"},
    {"question": "40. How to access value in dict d = {'a':10}?", "options": ["d('a')", "d['a']", "d.a", "get(a)"], "answer": "d['a']"},
    {"question": "41. How to get all keys from dict?", "options": ["d.values()", "d.keys()", "d.items()", "keys(d)"], "answer": "d.keys()"},
    {"question": "42. How to add new key-value to dict?", "options": ["d.add('x',10)", "d['x']=10", "add(d,'x',10)", "d.insert('x',10)"], "answer": "d['x']=10"},
    {"question": "43. How to remove item from dict?", "options": ["del d['x']", "d.remove('x')", "d.delete('x')", "remove(d,'x')"], "answer": "del d['x']"},
    {"question": "44. What is output of len({'a':1,'b':2})?", "options": ["1", "2", "3", "Error"], "answer": "2"},

    # ✅ Functions (without parameters)
    {"question": "45. How to define a function?", "options": ["function myFunc():", "def myFunc():", "create myFunc():", "define myFunc():"], "answer": "def myFunc():"},
    {"question": "46. What keyword is used to call a function?", "options": ["call", "run", "use", "None of these"], "answer": "None of these"},
    {"question": "47. How to call a function named greet?", "options": ["call greet", "greet()", "run greet()", "execute greet"], "answer": "greet()"},
    {"question": "48. What is default return type of function without return?", "options": ["0", "None", "Null", "False"], "answer": "None"},
    {"question": "49. What does return do?", "options": ["End function", "Skip code", "Repeat code", "None"], "answer": "End function"},
    {"question": "50. Can function call itself in Python?", "options": ["Yes (Recursion)", "No", "Only built-in", "Sometimes"], "answer": "Yes (Recursion)"}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get-quiz')
def get_quiz():
    return jsonify(quiz_data)

if __name__ == '__main__':
    app.run(debug=True)
