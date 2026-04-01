# calculator.py

def add(x, y):
    """
    这个函数用于计算两个数字的和。
    """
    return x + y

def subtract(x, y):
    """
    这个函数用于计算两个数字的差。
    """
    return x - y

def multiply(x, y):
    """
    这个函数用于计算两个数字的积。
    """
    return x * y

def divide(x, y):
    """
    这个函数用于计算两个数字的商。
    它会检查除数是否为零。
    """
    if y == 0:
        return "错误：除数不能为零！"
    return x / y

def main():
    """
    这是程序的主函数，负责与用户交互并调用其他函数。
    """
    print("--- 简单命令行计算器 ---")
    print("请选择操作：")
    print("1. 加法")
    print("2. 减法")
    print("3. 乘法")
    print("4. 除法")

    choice = input("输入你的选择 (1/2/3/4): ")

    num1 = float(input("输入第一个数字: "))
    num2 = float(input("输入第二个数字: "))

    if choice == '1':
        print(f"{num1} + {num2} = {add(num1, num2)}")
    elif choice == '2':
        print(f"{num1} - {num2} = {subtract(num1, num2)}")
    elif choice == '3':
        print(f"{num1} * {num2} = {multiply(num1, num2)}")
    elif choice == '4':
        print(f"{num1} / {num2} = {divide(num1, num2)}")
    else:
        print("非法输入，请选择 1 到 4 之间的数字。")

# 当这个脚本被直接运行时，调用 main 函数
if __name__ == "__main__":
    main()