import pandas as pd

orders = [
    {"order_id": "O001", "customer": "张三", "city": "上海", "category": "办公设备", "amount": 8500, "status": "已完成", "remark": "需开专票"},
    {"order_id": "O002", "customer": "李四", "city": "杭州", "category": "耗材", "amount": 1200, "status": "已完成", "remark": None},
    {"order_id": "O002", "customer": "李四", "city": "杭州", "category": "耗材", "amount": 1200, "status": "已完成", "remark": None},
    {"order_id": "O003", "customer": "王五", "city": "北京", "category": "服务器", "amount": 15000, "status": "已取消", "remark": "客户改单"},
    {"order_id": "O004", "customer": "赵六", "city": None, "category": "办公设备", "amount": 6000, "status": "已完成", "remark": "加急"},
    {"order_id": "O005", "customer": "钱七", "city": "杭州", "category": "软件服务", "amount": 12000, "status": "已完成", "remark": "年度续费"},
    {"order_id": "O006", "customer": "孙八", "city": "深圳", "category": "耗材", "amount": None, "status": "已完成", "remark": "待补金额"},
    {"order_id": "O007", "customer": "周九", "city": "上海", "category": "软件服务", "amount": 5000, "status": "已完成", "remark": None},
    {"order_id": "O008", "customer": "吴十", "city": "深圳", "category": "办公设备", "amount": 3200, "status": "已完成", "remark": "常规采购"},
]

pd.DataFrame(orders).to_csv("dirty_orders.csv", index=False, encoding="utf-8-sig")
print("dirty_orders.csv 已生成")
