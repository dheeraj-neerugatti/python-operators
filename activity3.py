print("enter marks obtained in all four subjects:")
math = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
hindi = int(input("hindi :"))
sum = math+english+science+hindi
print("sum of marks is", sum)
percentage = (sum /400)*100
print("percentage is", percentage)