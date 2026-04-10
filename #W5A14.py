#W5A14
# hàm compute(a, b, op) thực hiện phép tính a (+|-|*|/) b tùy theo ký tự op. 
def computer(a, b, op):
    if op=="+":
        return a+b
    elif op=="-":
        return a-b
    elif op=="*":
        return a*b
    elif op=="/":
        return a/b
    else:
        return "Invalid operator"
a, b = map(int, input().split())
op = input()
print(computer(a, b, op))
