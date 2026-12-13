import pandas as pd

df = pd.DataFrame({
    "order_id": ["O001","O002","O003","O004","O005","O006"],
    "city":     ["上海","杭州","北京","上海","杭州","深圳"],
    "amount":   [8500, 1200, 15000, 6000, 5000, 3200],
    "status":   ["已完成","已完成","已取消","已完成","已完成","已完成"],
})
row_1 = {}

# 1	各城市金额总和（用 if/else，不用 get）
# 上海14500 / 杭州6200 / 北京15000 / 深圳3200
for i,row in df.iterrows():
    city = row["city"]
    amount = row["amount"]
    if city in row_1:
        row_1[city] = row_1[city]+amount
    else:
       row_1[city] = amount
print(row_1)




# 2	各城市订单笔数
# 上海2 / 杭州2 / 北京1 / 深圳1
total ={}
for i,row in df.iterrows():
    city = row["city"]
    if city in total:
        total[city] = total[city]+1
    else:
        total[city] = 1

print(total)

# 3	已完成订单平均金额
# （2 位小数）	4780.00
sum = 0
count = 0
total = {}
for i,row in df.iterrows():
    if row["status"] == "已完成":
        sum = row["amount"] +sum
        city = row["city"]
        count = count +1
# print(sum)
# print(count)
print(f"{(sum/count):.2f}")


# 4	金额最高的订单号和金额
# （不用 max）	O003 15000
max_amount = 0
max_order = ""
for i,row in df.iterrows():
    if row["amount"]>max_amount:
        max_order = row["order_id"]
        max_amount = row["amount"]
print(max_order,max_amount)


