#作用域
#含义：指的是变量生效的范围，分为两种：全局变量和局部变量
#全局变量：函数外部定义的变量，在整个文件中都是有效的
#局部变量：函数内部定义的变量，从定义位置开始到函数定义结束位置有效。在函数体内部临时保存数据
#不同的函数内部即使变量名相同，用的也不是同一个变量，各自的作用域不同不冲突
a=100   #全局变量
def test1():
    print("这是test1中a的值：",a)
def test2():
    a=120  #局部变量
    print("这是test2中a的值：",a)
print("这是调用函数前a的值：",a)  #这里的a调用的是全局变量
test1()    #函数test1()内部没有重新定义a的值，这里的a用的是全局变量
test2()    #函数test2()内部重新定义了局部变量，这里的a用的是局部变量
print("这是调用函数后a的值：",a)   #函数调用结束后，a的值是全局变量
#在函数内部命名一个和全局变量同名的局部变量并赋值，全局变量的值不变
#在函数内部修改全局变量的的值，可以使用global关键字
#global：将变量声明为全局变量
#格式：global 变量名
a=100   #全局变量
def test1():
    print("这是test1中a的值：",a)
def test2():
    global a
    a=120  #局部变量
    print("这是test2中a的值：",a)
print("这是调用函数前a的值：",a)   #这里的a调用的是全局变量100
test1()                        #函数test1()内部没有重新定义a的值，这里的a用的是全局变量100
test2()                        #函数test2()内部重新声明并对全局变量赋值，全局变量变为120
print("这是调用函数后a的值：",a)   #调用的是全局变量120
#同名函数定义，新定义的函数会覆盖原来的函数，调用的永远是函数调用语句前面的最近的那个函数

#nonlocal(将变量声明为外层变量(外层函数的局部变量,而且不能是全局变量))
#作用：用来声明外层的局部变量，只能在嵌套函数中使用，在外部函数先进行声明，内部函数nonlocal声明
a=10
def outer():
    a=5
    def inner():
        a=20
        print("inner函数中a的值是：",a) #内函数自己定义了a，这里的a调用的是内函数的局部变量a
    inner()
    print("outer函数中a的值是：",a)
outer()

def outer():
    a=5
    def inner():
        print("inner函数中a的值是：",a) #内函数自己没有定义a，且内函数也是在外函数里的，这里的a调用的是外函数的局部变量a
    inner()
    print("outer函数中a的值是：",a)
outer()

def outer():
    a=5
    def inner():
        nonlocal a   #对外函数的局部变量进行声明修改，相当于在函数中用global对全局变量进行修改
        a=20
        print("inner函数中a的值是：",a)
    inner()
    print("outer函数中a的值是：",a)
outer()

def outer():
    a=5
    def inner():
        a=20
        def inner1():
            nonlocal a   #对外函数的局部变量进行声明修改，inner1的外层函数是inner，所以只是将inner的a修改为30,outer的a仍为5
            a=30
            print("inner1中a的值是：",a)
        inner1()
        print("inner函数中a的值是：", a)
    inner()
    print("outer函数中a的值是：",a)
outer()
#nonlocal只能对其上一层函数的局部变量进行修改

#匿名函数
#语法：函数名=lambda 形参：返回值(表达式)
#lambda是定义匿名函数的关键字，相当于函数的def
#调用：结果=函数名(实参)
#普通函数
def add(a,b):
    return a+b
print(add(1,2))
#匿名函数
add=lambda a,b:a+b
print(add(1,2))
#a,b就是匿名函数的形参，a+b就是返回值的表达式
#lambda不需要写return来返回值，表达式的结果本身就是返回值

