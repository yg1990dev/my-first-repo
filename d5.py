# =============================================
# D5 Python 语法练习
# 运行：在 VS Code 终端里敲  python d5.py
# 规则：在每道题的“在这里写”下面写代码；不确定就先跑，报错贴给我
# =============================================

# ---------- 第一组：变量与字符串 ----------

# 【练习 1】变量与 f-string
# 定义三个变量：name = "YG"，age = 30，city = "沈阳"
# 用 f-string 打印：你好，YG！我来自沈阳，今年 30 岁。
# 在这里写：
name = "YG"
age = 30
city = "沈阳"
print(f"你好，{name}！我来自{city}，今年{age}岁。")


# 【练习 2】字符串方法
# 已知 s = "  hello python  "
# 打印：① strip() 去掉首尾空格后的结果 ② upper() 全大写 ③ len() 长度（去空格后的）
# 在这里写：
s = "  hello python  "
print(s.strip())
print(s.upper())
print(len(s.strip()))

# 【练习 3】字符串切片
# 已知 word = "programming"
# 打印前 4 个字符、后 4 个字符
# 在这里写：
word = "programming"
print(word[:4])
print(word[-4:])


# 【练习 4】f-string 里做计算
# 已知 price = 199，count = 3
# 用 f-string 打印：总价：597 元
# 在这里写：
price = 199
count = 3
print(f"总价:{price * count}元")


# ---------- 第二组：list 与 dict ----------

# 【练习 5】列表基础
# 已知 langs = ["Python", "Git", "SQL"]
# 打印第一个元素、最后一个元素、列表长度；然后 append("Linux")，再打印整个列表
# 在这里写：
langs = ["Python", "Git", "SQL"]
print(langs[0])
print(langs[-1])
print(len(langs))
langs.append("Linux")
print(langs)



# 【练习 6】列表切片与 sum
# 已知 nums = [1, 2, 3, 4, 5]
# 打印前三个元素 nums[:3]，以及所有元素之和 sum(nums)
# 在这里写：
nums = [1, 2, 3, 4, 5]
print(nums[:3])
print(sum(nums))


# 【练习 7】字典基础
# 已知 user = {"name": "YG", "city": "沈阳", "goal": "接单"}
# 打印 user["name"] 的值；添加 "level": 1；打印所有键 user.keys()
# 在这里写：
user = {"name": "YG", "city": "沈阳", "goal": "接单"}
print(user["name"])
user["level"]=1
print(user.keys())


# 【练习 8】遍历字典
# 仍用 user（加上 level 之后）
# 用 for 循环打印每一项：键 = 值
# 在这里写：
for a, b in user.items():
    print(f"{a}={b}")


# ---------- 第三组：if 与 for ----------

# 【练习 9】if / elif / else
# 已知 score = 85
# 规则：>= 90 打印 "优秀"；>= 60 打印 "及格"；否则打印 "不及格"
# 在这里写：
score = 85
if score >= 90:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("不及格")


# 【练习 10】for 循环
# 已知 langs = ["Python", "Git", "SQL", "Linux"]
# 打印：第 1 项：Python / 第 2 项：Git …（编号从 1 开始）
# 提示：用 enumerate(langs, start=1)
# 在这里写：
langs = ["Python", "Git", "SQL", "Linux"]
for a, b in enumerate(langs, start=1):
    print(f"第 {a} 项： {b}")
