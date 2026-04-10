#W5A7
#Viết hàm giả lập một máy tính bỏ túi.
#Hàm thực hiện tính toán kết quả của phép toán giữa số \( num1 \) và \( num2 \) 
# với toán tử \( operator \)
#Biết các toán tử đơn giản thực hiện phép toán lần lượt là:
#Phép trừ \( - \) Phép cộng \( + \)
#Phép chia \( / \) Phép nhân \( * \)
#Kết quả làm tròn đến chữ số thập phân thứ hai.
#Đầu vào: Hai số thực và phép toán cần thực hiện (trong số các phép toán \(+, -, *, /\)).
#Đầu ra: Kết quả phép toán. 

def may_tinh(num1, num2, operator):
    if operator=="+":
        return( round(num1+num2, 2))
    elif operator=="-":
        return( round(num1-num2, 2))
    elif operator=="*":
        return( round(num1*num2, 2))
    elif operator=="/":
        return( round(num1/num2, 2))
    else:
        return None

num1= float(input())
num2= float(input())   
operator= input()
print(may_tinh(num1, num2, operator))