#查找
#find:检测某个子字符串是否包含在字符串中，如果在就返回这个子字符串开始位置的下标，否则就返回-1
#语法:find(子字符串，开始位置下标，结束位置下标)
#开始位置和结束位置下标可以省略，表示在整个字符串中查找
name='chxxsg'
print(name.find('ch'))
print(name.find('x',3))

#index():检测某个子字符串是否包含在字符串中，如果在就返回这个子字符串开始位置的下标，否则就报错
#语法:index(子字符串，开始位置下标，结束位置下标)

#count():返回某个子字符串在整个字符串中出现的次数，没有就返回0
#count(子字符串，开始位置下标，结束位置下标)

#判断
#startswith():判断是否以某个子字符串开头，是的话返回True，不是的话返回False。
#语法：startswith(子字符串，开始位置下标，结束位置下标)
a='chxcjj'
print(a.startswith('ch'))
print(a.startswith('x',3,5))

#endswith():判断是否以某个子字符串结尾，是的话返回True，不是的话返回False。
#语法：endswith(子字符串，开始位置下标，结束位置下标)
a='chxcjj'
print(a.endswith('cjj'))
print(a.startswith('j',1,2))

#isupper():检测字符串中所有字母是否都是大写，是的话返回True，不是的话返回False
#语法:isupper() 无参数
print(a.isupper())

#islower():检测字符串中所有字母是否都是小写，是的话返回True，不是的话返回False
#语法:islower() 无参数
print("cjj".islower())

#修改元素
#replace():替换
#语法:replace(旧内容，新内容，替换次数)
#替换次数可以省略，默认全部替换
b='好好学习，天天向上'
print(b.replace("天","时"))
print(b.replace("天","时",1))

#split():指定分隔字符来切割字符串,以列表的形式返回，这个分隔的字符是要字符串中原来就含有的，被选为分割的字符在返回的列表中被替换为逗号','
c='hello，python'
print(c.split('e'))
print(c.split('o',2)) #可以指定分割次数
#如果字符串中不包含分割内容，就不进行分割，会作为一个整体

#capitalize:将字符串的第一个字母转为大写，其余字母小写，返回新的字符串
#语法:capitalize() 无参数
print('chxlovecjj'.capitalize())

#lower():大写字母转为小写
print('CHXlovecjj'.lower())

#upper():小写字母转为大写
print('CHXlovecjj'.upper())




