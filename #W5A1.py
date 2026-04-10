#W5A1
#Viết hàm truyền vào hai số nguyên a, b. Trả về số lớn hơn trong hai số. def Max_Of_Two( a, b) ->int
def Max_Of_Two(a, b)-> int:
    if a>b:
        return a
    else:
        return b
a= int(input())
b= int(input())
if __name__=="__main__":
    print(Max_Of_Two(a, b))
    