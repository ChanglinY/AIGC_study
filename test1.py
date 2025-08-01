# =============== 第一部分：列表(List) ===============
'''
列表是**有序、可变**的数据集合，用方括号 [] 表示，元素间用逗号分隔。
'''

# 示例1: 创建与访问列表
fruits = ["苹果", "香蕉", "橙子"]
print(fruits[0])        # 输出第一个元素 → "苹果"
print(fruits[-1])       # 输出最后一个元素 → "橙子"
print(fruits[1:3])      # 切片输出 → ["香蕉", "橙子"]

# 示例2: 修改列表元素
fruits[1] = "葡萄"      # 修改第二个元素
fruits.append("草莓")    # 在末尾添加元素
fruits.insert(0, "芒果") # 在开头插入元素
fruits.pop()            # 删除最后一个元素
del fruits[1]           # 删除第二个元素
print(f"修改后的列表: {fruits}")  # 查看最终结果

# 示例3: 列表常用方法
nums = [3, 1, 4, 1, 5]
print(len(nums))        # 获取长度 → 5
print(sum(nums))        # 求和 → 14
print(nums.count(1))    # 计数 → 2
nums.sort()             # 排序 → [1, 1, 3, 4, 5]
print(f"排序后: {nums}")


# =============== 第二部分：字典(Dictionary) ===============
'''
字典是**键值对(key-value)**的无序集合，用花括号{}表示，键必须是不可变类型
'''

# 示例1: 创建与访问字典
student = {"name": "小明", "age": 18, "courses": ["数学", "英语"]}
print(student["name"])               # 通过键访问 → "小明"
print(student.get("gender", "未知")) # 安全访问 → "未知"(键不存在时返回默认值)

# 示例2: 修改字典元素
student["age"] = 19        # 修改值
student["gender"] = "男"    # 添加新键值对
del student["courses"]      # 删除键值对
phone = student.pop("age")  # 删除并返回值
print(f"修改后的字典: {student}, 取出的年龄值: {phone}")

# 示例3: 遍历字典
print("\n遍历字典:")
for key, value in student.items():
    print(f"{key}: {value}")  # 遍历所有键值对


# =============== 第三部分：函数(Function) ===============
'''
函数是**可重用代码块**，用def定义，支持参数与返回值
'''

# 示例1: 基础函数定义
def greet(name):
    """打招呼函数"""
    return f"你好，{name}！"

print(greet("李雷"))  # 调用函数 → "你好，李雷！"

# 示例2: 带默认参数的函数
def power(x, n=2):
    """计算x的n次幂(默认平方)"""
    return x ** n

print(power(3))     # 使用默认参数 → 9
print(power(3, 3))  # 传入n值 → 27

# 示例3: 使用函数的实际应用
def calculate_price(price, quantity, discount=0.9):
    """计算商品总价(含折扣)"""
    total = price * quantity * discount
    return round(total, 2)  # 保留两位小数

print(calculate_price(10, 5))      # 使用默认折扣 → 45.0
print(calculate_price(10, 5, 0.8)) # 指定折扣 → 40.0


# =============== 第四部分：综合应用案例 ===============
'''
学生信息管理系统(简化版)
使用列表存储字典，结合函数实现功能
'''

# 学生列表(存储字典)
students = []

# 函数1: 添加学生
def add_student():
    name = input("输入学生姓名: ")
    age = int(input("输入学生年龄: "))
    students.append({"name": name, "age": age})
    print(f"✅ 已添加学生: {name}")

# 函数2: 显示学生
def show_students():
    print("\n当前学生列表:")
    for stu in students:
        print(f"姓名：{stu['name']}，年龄：{stu['age']}")

# 函数3: 查找学生
def find_student(name):
    for stu in students:
        if stu["name"].lower() == name.lower():
            return stu
    return None

# 主程序
if __name__ == "__main__":
    print("\n===== 学生信息管理系统 =====")
    while True:
        choice = input("\n请选择操作: 1添加 2查看 3查找 4退出 → ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            name = input("输入查找姓名: ")
            result = find_student(name)
            print(result if result else "⚠️ 未找到该学生")
        elif choice == "4":
            print("系统已退出")
            break
        else:
            print("无效选择，请重新输入")


# =============== 避坑指南 ===============
'''
常见错误及避免方法：
1. 列表索引越界: 确保索引在0到len(list)-1范围内
2. 字典键不存在: 使用dict.get(key, default)代替直接访问
3. 函数参数传递: 位置参数必须在关键字参数之前
4. 字典键类型: 键必须是不可变类型(字符串/数字/元组)
'''