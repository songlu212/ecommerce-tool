# -*- coding: utf-8 -*-

print("=== 欢迎使用跨境电商利润计算器 ===")

# 1. 定义商品的成本、运费和名称
product_name = "便携式风扇"
cost_price = 30.0    # 成本价
shipping_fee = 15.0  # 运费

# 2. 让用户输入售价
sell_price = input("请输入商品的售价（元）：")
# 注意：input 接收到的都是文字，必须转换成数字（float 浮点数）才能做计算
sell_price = float(sell_price)

# 3. 计算利润和利润率
profit = sell_price - cost_price - shipping_fee
profit_rate = (profit / sell_price) * 100

# 4. 打印结果
print("商品名字：", product_name)
print("你的利润是：", round(profit, 2), "元")
print("你的利润率是：", round(profit_rate, 2), "%")

# 5. 判断是否赚钱
if profit > 0:
    print("✅ 赚钱了！这笔生意可以做。")
elif profit == 0:
    print("⚠️ 刚好保本，白忙活一场。")
else:
    print("❌ 亏本了！赶紧调高售价或降低运费。")