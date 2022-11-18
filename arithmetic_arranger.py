import re

MAX_PROBLEMS = 5
MAX_DIGITS = 4
def arithmetic_arranger(problems, show_answer=False):
    upper_operands = []
    lower_operands = []
    signal = []

    if len(problems) > MAX_PROBLEMS:
       return ("Error: Too many problems.")
    else: 
        for problem in problems:
            if re.search('[*/]',problem):
                return ("Error: Operator must be '+' or '-'.")
            elif not (re.findall('(.+?)\s',problem)[0].isdigit() and re.findall('[+-]\s(.+)',problem)[0].isdigit()):
                return ("Error: Numbers must only contain digits.")
            else:
                operands = re.findall('[0-9]+',problem)
                if len(operands[0]) > MAX_DIGITS or len(operands[1]) > MAX_DIGITS:
                    return ("Error: Numbers cannot be more than four digits.")
                else:
                    upper_operands.append(operands[0])
                    lower_operands.append(operands[1])
                    signal.append(re.findall('[+-]',problem)[0])
    line1 = ''
    line2 = ''
    line3 = ''
    dash_line = ''
    spacer = ' '*4
    for index in range(len(problems)):
        width = max(len(upper_operands[index]), len(lower_operands[index]))
        line1 += ' ' + ' ' + upper_operands[index].rjust(width) + spacer
        line2 += signal[index] + ' ' + lower_operands[index].rjust(width) + spacer
        dash_line += '-'*(width + 2) + spacer

        if signal[index] == "+":
            res = str(int(upper_operands[index])+int(lower_operands[index])) 
            line3 += ' '*(2 - len(res) + width) + res + spacer
        else:
            res = str(int(upper_operands[index])-int(lower_operands[index])) 
            line3 += ' '*(2 - len(res) + width) + res + spacer
    
    line1 = line1.rstrip()
    line2 = line2.rstrip()
    line3 = line3.rstrip()
    dash_line = dash_line.rstrip()
    
    if show_answer:
        arranged_problems =  (line1 + "\n" + line2 + "\n" + dash_line + "\n" + line3)
    else:
        arranged_problems =  (line1 + "\n" + line2 + "\n" + dash_line)
        

    return arranged_problems
                    
    

print(arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"],True))
print(arithmetic_arranger(["32 + 6456", "3801 - 2", "45 + 43", "1223 + 49"],True))
