h = int(input("Введите часы: "))
m = int(input("Введите минуты: "))
s = int(input("Введите секунды: "))
def time(h,m,s):
    return h * 3600 + m * 60 + s
print(time(h,m,s))
