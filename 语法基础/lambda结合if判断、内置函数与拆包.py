#lambda结合if判断
comp=lambda a,b:"a比b小" if a<b else "a大于b"  #a和b是形参,比较大小
print(comp(5,8))
#lambda只能实现简单的逻辑，如果逻辑复杂且代码量较大，不建议使用lambda,降低代码的可读性，为后期的代码维护增加困难

#内置函数
#查看所有的内置函数
import builtins
print(dir(builtins))
#大写字母开头一般是内置常量名，小写字母开头一般是内置函数名
# abs():返回绝对值
print(abs(-10))
# sum():求和
print(sum([1,2,3])) #sum函数传的参数是可迭代对象，只能数字求和
print(sum({1,2,3}))
# min():求最小值
# max():求最大值
print(min(4,1,8))
print(max(4,1,8))
print(min(-8,5,key=abs))  #指定key参数的比较类型为绝对值
# zip():将可迭代对象作为参数，将对象中对应的元素打包成一个个元组
#如果元素个数不一致，就按照长度最短的返回
li=[1,2,3]
li2=['a','b','c']
print(zip(li,li2)) #打包元素为数组
#取出打包好的元组
#第一种方式：通过for循环
for i in zip(li,li2):        #调用zip(li,li2)生成一个迭代器对象
    print(i)
#第二种方式：转换成列表打印
print(list(zip(li,li2)))     #再次调用zip(li,li2)生成一个新的迭代器对象，尽管代码相同
# map():可以对可迭代对象中的每一个元素进行映射，分别执行
# map(func,iter) func为自定义函数表达式，iter为可迭代对象，每个iter里面的元素都会去执行func函数
li={1,2,3}
def funa(x):
    return x*5
mp=map(funa,li)               #生成的mp是一个迭代器对象，且只生成了一次
print(mp)
#取出
for i in mp:                  # map()返回的是一个迭代器（iterator），而不是列表。迭代器的特点是：
   print(i)                   # 一次性消费：每个元素只能被访问一次
print(list(mp))               # 惰性求值：元素在需要时才被计算
                              # 状态保持：迭代器会记住当前的位置
# reduce():先把对象中的两个元素取出，计算出一个值然后保存，接下来把这个计算值与第三个元素进行计算
#使用时需要先导入包:from functools import reduce
# reduce(function,sequence)   function--必须是接收两个参数的函数，sequence--序列：可迭代对象
from functools import reduce
li=[1,2,3,4]
def add(x,y):
    return x+y
res=reduce(add,li)
print(res)   #先取出li中的1和2当做x和y，此时计算返回的1+2=3作为x，取出li中的3作为y，依次计算，得出结果为10

#拆包：对于函数中的多个返回数据，去掉元组、列表或者字典，直接获取里面数据的过程
tua=(1,2,3,4)
print(tua)  #打印的是元组整体形式
#方法一：
a,b,c,d=tua
print(a,b,c,d)
#要求元组内的个数与接收的变量个数相同，对象内有多少个数据就需要定义多少个变量接收>关键是要获知对象中元素个数

#一般在获取元组值的时候使用
#方法二：
a,*b=tua
print(a,b)
c,d,e=b
print(c,d,e)
#一般在函数调用时使用
def funa(a,b,*args):
    print(a,b)
    print(args,type(args))
funa(1,2,3,4,5,6,7)















