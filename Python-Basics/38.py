abc=["toán","english","văn","tin học", "clb"]
print(f"{abc[-1::-1]}")
abc.append("âm nhạc")
print(f"{abc} ")
abc.insert(0,"âm nhạc")
print(abc)
abc[2]="tiếng anh"
print(abc)
print(abc.index("văn"))
#abc.index("văn")=="địa lý"
abc[abc.index("văn")]="địa lý"
print(abc)
abc.pop(1)
print(abc)
abc.remove("clb")
print(abc)