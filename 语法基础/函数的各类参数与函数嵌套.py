#必备参数(位置参数)
#含义：传递和定义参数的顺序及个数必须一致
#格式：def func(a,b,c,...)
def funa(name1,name2,name3):
    print(name1)
    print(name2)
    print(name3)
funa("chx","cjj","zzq")
#函数写了几个形参，调用函数时就要传相应数量的实参

#默认参数(缺省参数)
#含义：为参数提供默认值，调用参数时可不传该默认参数的值
#所有的位置参数必须出现在默认参数前(当调用函数传值时少给了值，默认参数自己有值不会占用传的值)，包括函数定义和调用
#格式：def func(a=12) 就是函数定义时固定给定参数
def funb(a=8):
    print(a)
funb()
funb(200)  #没有给函数传值，函数就会使用默认值，给函数传了值函数就会用传的值

#可变参数
#含义：传入的值的数量是可以改变的，可以传入多个，也可以不传
#格式：def func(*args)  这个*一定要带，不然就成了必备参数了。只要带了*就可以，可以把args换成其他名称
def func(*args):
    print(args)
    print(type(args))
func(1,2,3,4)
#给func传多个值，以元组的形式接收

#关键字参数
#格式：def func(**kwargs)
def fund(**kwargs):
    print(kwargs)
    print(type(kwargs))
fund()
fund(name='chx',age=18)
#以字典形式接收参数并输出,传值以键=值的形式传值
#作用：可以扩展函数的功能

#函数嵌套
#嵌套调用
#含义:在一个函数里面调用另外一个函数
def study():
    print("晚上在学习",end='')
def course():
    study()    #在course()函数内调用study()函数
    print("python基础")
course()
#嵌套定义
#含义：在一个函数里面定义另外一个函数
def learn():
    print("晚上在学习")
    def kecheng():
        print('python基础')
    kecheng()  #定义了内函数要用就只能在外函数内部调用，使所以内函数的定义和调用的缩进是同级的。不要在内层函数里面调用外层函数，会陷入死循环
learn()  #只调用了外函数learn()并没有调用内函数kecheng()

