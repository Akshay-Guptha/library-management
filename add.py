import sys
def add_num(a,b):
    return a+b
if __name__=="__main__":
    num1=int (sys.argv[1])
    num2=int (sys.argv[2])
    result=add_num(num1,num2)
    print(f"First Number: {num1}")
    print(f"First Number: {num2}")
    print(f"sum: {result}")