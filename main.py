from urllib.parse import quote_plus
while True:
    #urllib 是 Python 的标准库，parse 是其中负责 URL 解析和处理的模块
    text = input("Enter your text: ")
    if text == "exit":
        break
    else:
        result = quote_plus(text)
        print(result)
   

