# import os
# # with open("C:\\Users\\15769\Desktop\\读文件.txt","r",encoding="utf-8") as f:
# #     data=f.read()
# # with open("C:\\Users\\15769\Desktop\\file.txt","a",encoding="utf-8") as f1:
# #     f1.write(data)

# # 结合起来就是
# with open("C:\\Users\\15769\Desktop\\读文件.txt","r",encoding="utf-8") as f, open("C:\\Users\\15769\Desktop\\file.txt","a",encoding="utf-8") as f1:
#     while True:
#         data=f.read(16)
#         if data is '':
#             break
#         f1.write(data)
#既然是没有前端的传文件，那就只能有两个文件路径用来传输数据了

# 多文件传输怎么实现也就是文件夹的复制（涉及递归调用）
# import os
# with open(r"C:\Users\15769\Desktop\屏幕截图 2026-06-26 113607.png","rb") as f,open(r"C:\Users\15769\Desktop\待办\1.png","wb") as f1:
#     while True:
#         data=f.read(1024)
#         if not data:
#             break
#         f1.write(data)

