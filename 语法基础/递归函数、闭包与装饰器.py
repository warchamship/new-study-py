#递归函数：如果一个函数在内部不调用其他的函数，而是调用它本身的话，这个函数就是递归函数
#条件：明确的结束条件--递归出口
#     每进行更深一层的递归时，问题规模相比上次递归都要有所减少
#     相邻两次重复之间有紧密的联系
def add():
    s=0
    for i in range(1,101):
        s+=i
    print(s)
add()
def add2(n):
    if n==1:
        return 1   #设置了递归出口，明确的结束条件
    return n+add2(n-1)
print(add2(5))
#用递归函数实现斐波那契数列
# 1、1、2、3、5、8...
def funa(n):
    if n==1 or n==2: # if n<=1:return n,也可以
        return 1
    return funa(n-1)+funa(n-2)
print(funa(20))
#实现递归函数，可以先用函数名写出递归规律式，再去寻找递归出口
#优点：代码简洁，逻辑清晰
#缺点：需要反复调用函数，耗内存，运行效率低

#闭包
#含义：在嵌套函数的前提下，内部函数使用了外部函数的变量，而且外部函数返回了内部函数，我们就把使用了外部函数变量的内部函数称为闭包，被内部函数使用
#外部变量称为闭包变量
#条件：1、函数嵌套 2、内层函数使用外层函数的局部变量 3、外层函数的返回值是内层函数的函数名
def outer():
    n=10
    def inner():
        print(n)
    return inner
print(outer())  #返回的是内部函数的内存地址,因为外部函数返回的是内部函数名，print(函数名)就是打印函数的内存地址
#调用
outer()()
#或者
oi=outer() #调用外函数，此时oi是内函数的引用
oi()       #引用调用内函数
def outer(m):
    n=10
    def inner():
        print(m+n)
    return inner
outer(20)()
print(id(outer(20)))
print(id(outer(30)))

a=1
print(id(a))
print(id(1))
a=2
print(id(a))
print(id(2))
#变量a的地址和所赋值的数字的地址一样，在python中数据的地址是固定的，被赋值的变量只是一个指向对应值地址的一个引用，
#就相当于是一个盒子，里面的数字不变，而变的是外面的标签。数据就是盒子里的数字，变量就是标签
#而在cpp中，变量的地址是被储存不变的，变的是在变量所在地址放的数据。这时变量就相当于那个盒子，里面装的数据是可以变的
def test():
    print('这是测试函数')
test()
te=test     #函数定义时的函数名也只是一个引用，只是指向该函数所在的位置
te()        #通过重新定义函数名引用来调用函数
print(id(test),id(te))
def outer(m):
    print('outer()函数中的值：',m)
    def inner(n):
        print('inner()函数中的值：',n)
        return m+n
    return inner
oi=outer(20)
print(oi(30))
print(oi(40))   #此时闭包变量m=20，两次调用内部函数使用的是同一份闭包变量

#装饰器
#含义：本质上是一个闭包函数，它可以让其他函数在不需要做任何代码变动的前提下增加额外的功能，装饰器的返回值也是一个函数对象
#需要满足一下两点：1、不修改原程序或函数的代码 2、不改变函数或程序的调用方法
def test():
    print('chx')
test()   #此时发现此函数缺少一些功能，可以将功能写成另外的函数，把新写的函数当做参数传入现在这个函数，这不是装饰器
def new():
    print('chxcjj')
def test(fn):
    print('chx')
    fn()
test(new)
#标准装饰器
def send():
    print('发送消息')
def outer(fn):   #给外层函数传入函数变量名作为形参，是被装饰的函数名
    def inner():
        print("登录...")
        fn()   #内层函数中调用外层函数形参函数，实现闭包，后续就可以在外部扩写函数再传入外层函数，就可以实现内层函数不修改代码而增加功能
    return inner
outer(send)()
#语法糖
#格式：@外层函数名
#     def 新增功能的函数
#         ...
#直接调用新增功能函数，就会实现内层函数，相当于实现'外层函数()()'
def outer(fn):
    def inner():
        print("登录...")
        fn()
    return inner
@outer
def send():
    print('发送消息')
send()
@outer
def send2():
    print('呵呵呵')
send2()
#装饰的函数有参数
def outer(fn):
    def inner(name):
        print(f"{name}是inner函数中的一个参数")
        fn(name)
    return inner
@outer
def send(name):
    print('这是被装饰的函数')
send('chx')

