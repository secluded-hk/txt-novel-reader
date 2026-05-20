def read_book(file_path="./novel.txt", page_size=15):
    """
    小说翻页阅读器
    :param file_path: 小说txt路径（和本程序放在同一个文件夹即可）
    :param page_size: 每页显示多少行
    """
    try:
        # 读取小说全部内容（自动处理UTF-8中文）
        with open(file_path, "r", encoding="utf-8") as f:
            lines = [line.rstrip("\n") for line in f.readlines()]

        total_lines = len(lines)
        if total_lines == 0:
            print("⚠️  小说文件是空的，将使用示例内容")
            lines = [
                "=== 示例小说 ===\n",
                "第一章：故事的开端\n",
                "主角来到了一个陌生的世界...\n",
                "这里充满了未知的冒险和挑战。\n",
                "他决定踏上旅程，寻找传说中的宝藏。\n",
                "一路上，他遇到了各种各样的伙伴和敌人。\n",
                "最终，他能否实现自己的目标呢？\n"
            ]
            total_lines = len(lines)

        current_line = 0  # 当前读到第几行

        print("=" * 50)
        print("📖 小说翻页阅读器已启动")
        print(f"总页数：{(total_lines + page_size - 1) // page_size}")
        print("操作说明：回车 = 下一页 | b + 回车 = 上一页 | q + 回车 = 退出")
        print("=" * 50)

        while True:
            # 计算当前页内容
            end_line = min(current_line + page_size, total_lines)
            current_page_lines = lines[current_line:end_line]

            # 清空屏幕（Windows/Linux/Mac通用）
            print("\n" * 3)

            # 显示当前页
            for line in current_page_lines:
                print(line)

            # 显示进度
            now_page = (current_line // page_size) + 1
            total_page = (total_lines + page_size - 1) // page_size
            print(f"\n----- 第 {now_page}/{total_page} 页 | 进度：{current_line}/{total_lines}行 -----")

            # 操作指令
            cmd = input("请输入指令（回车/下一页，b/上一页，q/退出）：").strip().lower()

            if cmd == "q":
                print("\n👋 退出阅读器，下次打开会继续从当前位置阅读！")
                break
            elif cmd == "b":
                # 上一页
                if current_line > 0:
                    current_line = max(0, current_line - page_size)
                else:
                    print("\n⚠️ 已经是第一页啦！")
            else:
                # 下一页（默认）
                if current_line + page_size < total_lines:
                    current_line += page_size
                else:
                    print("\n✅ 已经读到小说最后一页！")

    except FileNotFoundError:
        print(f"❌ 错误：未找到文件 {file_path}")
        print("正在创建示例文件 novel.txt...")
        # 创建一个示例文件
        with open("./novel.txt", "w", encoding="utf-8") as f:
            f.write("=== 示例小说 ===\n")
            f.write("这是一个自动生成的示例文件。\n")
            f.write("请把你的小说文件改名为 novel.txt 并替换掉这个文件。\n")
            f.write("示例内容：\n")
            f.write("第一章：故事的开端\n")
            f.write("主角来到了一个陌生的世界...\n")
            f.write("这里充满了未知的冒险和挑战。\n")
            f.write("他决定踏上旅程，寻找传说中的宝藏。\n")
            f.write("一路上，他遇到了各种各样的伙伴和敌人。\n")
            f.write("最终，他能否实现自己的目标呢？\n")
        print("✅ 已创建示例文件，请重启程序开始阅读！")
    except Exception as e:
        print(f"❌ 发生错误：{e}")

# 启动阅读器
if __name__ == "__main__":
    read_book(page_size=18)
