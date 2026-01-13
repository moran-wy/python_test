def collatz(number):
    """
    判断参数奇偶，并返回值
    """
    if number % 2 == 0:
        result = number // 2
        print(f"{number}是偶数: {number} // 2 = {result}")
    else:
        result = 3 * number + 1
        print(f"{number}是奇数: 3 * {number} + 1 = {result} ")

    return result

# 主函数
def main():
    print("===Collatz序列计算器===")
    # 主循环，循环序列计算器
    while True:
        try:
            user_input = input("请输入一个正整数(或输入'q'退出): ")
            # 判断输入为q
            if user_input == "q":
                print("程序结束。")
                break
            # 字符串转变为int类型
            number = int(user_input)
            #判断输入小于等于0如何处理
            if number <= 0:
                print("错误：请输入一个正整数！")
                continue

            print(f"\n计算Collatz序列, 起始值: {number}")
            print("_" * 30)
            # 计数
            steps = 0
            #  计算序列，直到为1结束
            while number != 1:
                number = collatz(number)
                steps += 1
                if steps > 1000:
                    print("超过1000步, 可能进入无限循环？")
                    break

            print(f"\n从{number}到1共需要{steps}步")
            print("_" * 30)

        except ValueError:
            print("错误: 请输入一个有效的整数！")

if __name__ == "__main__":
    main()



