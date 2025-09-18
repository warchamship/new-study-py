#int():转换为一个整数，只能转换纯数字或者由纯数字组成的字符串(+/-只能写在纯数字字符串的最前面表示正负号)
#浮点型强转为整型会去掉小数点及小数点后面的数字，只保留整数部分
a1=1.2
print(int(a1),type(int(a1)))
a2='123'
print(type(int(a2)))

#float():转换为一个小数，只能转换纯数字或者由纯数字组成的字符串(+/-只能写在纯数字字符串的最前面表示正负号)
#整型转为为浮点型，会自动添加一位小数(.0)
print(float(2))
print(float('-11'))
print(float('1.23'))

#str():转换为字符串类型，任何类型都可以转换为字符串类型
b1=str(8)
print(b1,type(b1))
b2=1.000
print(b2,type(b2)) #float转换为str会去除末尾为0的部分，第一位为0不去除，保留一位小数

#eval():用来执行一个字符串表达式并返回表达式的值
print(10+10)
print(eval("10+10"))
print('10'+'10')
print(eval("'10'+'10'"))
#eval()可以实现list、dict、tuple和str之间的转换
#str->list
c1="[[1,2],[3,4]]"
c2=eval(c1)
print(c2,type(c2))
#str->dict
c3="{'name':'chx'}"
c4=eval(c3)
print(c4,type(c4))
#eval非常强大，但是不够安全，容易被恶意修改数据，不建议使用

#list():将一个可迭代对象转换成列表。只能传入一个参数
#支持转换成list的类型：str、tuple、dict、set
#str->list
print(list('chx'))
#tuple->list
print(list((1,'a',3)))
#dict->list  只会取键名作为列表的值
print(list({'name':'chx'}))
# set->list
print(list({1,2,'a',1}))  #集合转换为列表会先去重再转换

#tuple(s):将字符串序列s转换为一个元组
print(tuple('chx'))
print(tuple("124"))

#chr(s):将一个整数转换为一个字符
print(chr(1))
print(chr(12))