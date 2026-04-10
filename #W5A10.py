#W5A10
#Hai từ được gọi là đẳng cấu nếu các kí tự trong một từ có thể được ánh xạ để được từ còn lại. Ánh
#xạ một kí tự nghĩa là thay đổi toàn bộ các kí tự đó trong từ bởi một kí tự khác. Thứ tự của các kí tự
#được giữ không đổi. Hai kí tự khác nhau không thể ánh xạ đến cùng một kí tự, nhưng một kí tự có
#thể ánh xạ thành chính nó. Ví dụ, từ "abca" và "zbxz" là hai từ đẳng cấu vì ta có thể ánh xạ 'a' thành
#'z', 'b' thành 'b' và 'c' thành 'x'.
#Viết hàm trả về \(true\) nếu hai từ \(a\) và \(b\) là đẳng cấu, ngược lại \(false\). Bạn có thể giả sử hai
#từ đầu vào có cùng độ dài. 
def is_isomorphic(a, b):
    if len(a)!= len(b):
        return False
    map_a_to_b={}
    map_b_to_a={}
    for char_a, char_b in zip(a,b):
        if char_a in map_a_to_b and map_a_to_b[char_a]!= char_b:
            return False
        if char_b in map_b_to_a and map_b_to_a[char_b]!= char_a:
            return False
        map_a_to_b[char_a]= char_b
        map_b_to_a[char_b]= char_a
    return True 

a, b = input().split()
print(is_isomorphic(a, b))
