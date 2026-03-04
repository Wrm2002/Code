#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
个人待办事项管理器
功能：添加、查看、删除待办事项，支持用户交互操作
适合Python新手学习基础的列表操作、循环、条件判断和异常处理
"""

# 初始化待办事项列表
todo_list = []

def show_menu():
    """显示操作菜单"""
    print("\n===== 待办事项管理器 =====")
    print("1. 查看所有待办事项")
    print("2. 添加新的待办事项")
    print("3. 删除指定待办事项")
    print("4. 退出程序")
    print("==========================")

def view_todos():
    """查看所有待办事项"""
    if not todo_list:
        print("\n📝 你的待办事项列表为空！")
        return
    
    print("\n📋 你的待办事项：")
    for index, todo in enumerate(todo_list, start=1):
        print(f"   {index}. {todo}")

def add_todo():
    """添加新的待办事项"""
    todo = input("\n✏️  请输入要添加的待办事项：").strip()
    if todo:
        todo_list.append(todo)
        print(f"✅ 已添加待办事项：{todo}")
    else:
        print("❌ 待办事项不能为空！")

def delete_todo():
    """删除指定的待办事项"""
    if not todo_list:
        print("\n📝 暂无待办事项可删除！")
        return
    
    view_todos()
    try:
        index = int(input("\n🗑️  请输入要删除的待办事项序号：")) - 1
        if 0 <= index < len(todo_list):
            deleted_todo = todo_list.pop(index)
            print(f"🗑️  已删除待办事项：{deleted_todo}")
        else:
            print("❌ 输入的序号无效！")
    except ValueError:
        print("❌ 请输入有效的数字序号！")

def main():
    """程序主函数"""
    print("👋 欢迎使用待办事项管理器！")
    while True:
        show_menu()
        try:
            choice = int(input("\n请选择操作（1-4）："))
            if choice == 1:
                view_todos()
            elif choice == 2:
                add_todo()
            elif choice == 3:
                delete_todo()
            elif choice == 4:
                print("\n👋 感谢使用，再见！")
                break
            else:
                print("❌ 请选择1-4之间的数字！")
        except ValueError:
            print("❌ 请输入有效的数字！")

# 程序入口
if __name__ == "__main__":
    main()