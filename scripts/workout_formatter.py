def format_workout(floors):
    if floors > 50:
        comment = "太牛了！获得爬楼勋章 🏅"
    elif floors >= 20:
        comment = "很棒！继续保持 💪"
    else:
        comment = "加油，明天再多爬一点 🏃"
    
    return f"今天爬了 {floors} 层。{comment}"

def main():
    try:
        floors_input = input("请输入今天爬楼的层数: ")
        floors = int(floors_input)
        print("\n--- 生成的 Markdown 内容 ---")
        print(format_workout(floors))
    except ValueError:
        print("错误：请输入有效的数字。")

if __name__ == "__main__":
    main()
