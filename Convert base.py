digits= "0123456789ABCDEF"

def convertbase(num,base)->str:
    if num==0:
        return ""
    else:
        return convertbase(num//base,base)+ digits[num%base]

num= int(input("Enter a number: "))
base= int(input("Enter the base to convert to (2-16): "))
result= convertbase(num,base)
print(f"The number {num} in base {base} is: {result}")