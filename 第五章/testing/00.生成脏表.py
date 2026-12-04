import pandas as pd

raw_data = [
    {"lead_id": 101, "contact": "王工", "company": "杭州筑梦设计院", "industry": "建筑设计", "budget": 50000, "is_urgent": True, "note": "急需施工图查图工具，下周三上线"},
    {"lead_id": 102, "contact": "李总", "company": None, "industry": "跨境电商", "budget": None, "is_urgent": False, "note": "问一下AI客服怎么收费"},
    {"lead_id": 102, "contact": "李总", "company": None, "industry": "跨境电商", "budget": None, "is_urgent": False, "note": "问一下AI客服怎么收费"},  # 完全重复行
    {"lead_id": 103, "contact": "张经理", "company": "上海建工", "industry": "建筑施工", "budget": 120000, "is_urgent": False, "note": "想看批量审标书方案"},
    {"lead_id": 104, "contact": None, "company": "深圳智造科技", "industry": "智能制造", "budget": 15000, "is_urgent": True, "note": "产线质检报表自动汇总"},
    {"lead_id": 105, "contact": "赵总", "company": "义乌优品跨境", "industry": "跨境电商", "budget": 80000, "is_urgent": True, "note": "差评归因和合规审查系统"},
    {"lead_id": 106, "contact": "测试账号", "company": "内部测试", "industry": "测试", "budget": 999999, "is_urgent": False, "note": "开发自测数据，记得删掉"},
    {"lead_id": 107, "contact": "陈工", "company": "苏州工业园建设", "industry": "建筑设计", "budget": 45000, "is_urgent": True, "note": "需要私有化部署的图纸核对工具"},
    {"lead_id": 108, "contact": None, "company": None, "industry": None, "budget": None, "is_urgent": False, "note": None},  # 整行几乎全空
]

df = pd.DataFrame(raw_data)
# 注意：Windows 下导出给 Excel 看的 CSV 统一用 utf-8-sig，防止中文乱码
df.to_csv("dirty_leads.csv", index=False, encoding="utf-8-sig")
print("脏表 dirty_leads.csv 已生成，共", len(df), "行！")