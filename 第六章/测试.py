import re
s = "2h 20m"
r = re.search(r"(\d+)h", s)

print("1:", repr(r))
print("2:", repr(r.group()))
print("3:", repr(r.group(1)))
print("4:", repr(re.search(r"\d{4}-\d{2}-\d{2}", "1957-04-10 (US)").group()))
print("5:", repr(re.search(r"(\d{4})-(\d{2})-(\d{2})", "1957-04-10").groups()))

# 关键验证
print("6:", r == "2h")           # 你猜是？
print("7:", r.group() == "2h")