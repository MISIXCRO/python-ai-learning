import pandas as pd

reviews = [
    {"review_id": "R001", "product": "蓝牙降噪耳机", "rating": 1, "review": "充不进电，用了一周左耳完全没声音，找客服两天没人理"},
    {"review_id": "R002", "product": "蓝牙降噪耳机", "rating": 1, "review": "充不进电，用了一周左耳完全没声音，找客服两天没人理"},
    {"review_id": "R003", "product": "便携咖啡机", "rating": 2, "review": "盒子寄过来都压扁了，快递慢了一周，好在机器没坏"},
    {"review_id": "R004", "product": "便携咖啡机", "rating": 1, "review": "萃取漏水严重，烫到手了，宣传说不漏水纯属虚假宣传，准备平台投诉"},
    {"review_id": "R005", "product": "测试商品", "rating": 1, "review": "内部测试数据，请忽略"},
    {"review_id": "R006", "product": "桌面加湿器", "rating": 2, "review": None},
    {"review_id": "R007", "product": "桌面加湿器", "rating": 1, "review": "噪音像拖拉机一样根本睡不着，和详情页写的静音完全不符"},
    {"review_id": "R008", "product": "蓝牙降噪耳机", "rating": 2, "review": "音质一般，包装里少了一根充电线，申请补发流程太麻烦"},
]

pd.DataFrame(reviews).to_csv("dirty_reviews.csv", index=False, encoding="utf-8-sig")
print("dirty_reviews.csv 已生成，共", len(reviews), "行")