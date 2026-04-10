#W5A8
# viết một hàm để đếm xem có bao nhiêu vị trí bit khác nhau giữa hai số nguyên x và y.
def dem_bit(x, y):
    a= format(x, 'b')
    b= format(y, 'b')
    count=0
    for i in range(len(a)):
        if a[i]!=b[i]:
            count+=1
    return count
x,y= map(int, input().split())
print(dem_bit(x, y))
