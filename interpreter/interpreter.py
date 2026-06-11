bieuthuc = input("Expression: ").split()
a = int(bieuthuc[0])
dau = bieuthuc[1]
b = int(bieuthuc[2])
ketqua = 0
if dau == "+":
    ketqua = a+b
if dau == "-":
    ketqua = a-b
if dau == "*":
    ketqua = a*b
if dau == "/":
    ketqua = a/b
print(float(ketqua))
