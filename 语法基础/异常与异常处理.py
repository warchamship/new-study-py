#异常：是一个事件，这个事件在程序执行的过程中发生，影响了程序的正常执行
#常见异常种类：
# AttributeError:试图访问一个对象没有的属性
# IOError:输入/输出异常。基本上是无法打开文件
# ImportError:无法引入模块或包。基本上是路径问题或名称错误
# IndentationError:语法错误(的子类)。代码没有正确对齐
# IndexError:下标索引超出序列边界
# KeyError:试图访问字典里不存在的键。与字典有关
# KeyboardInterrupt:用户中断执行(通常是ctrl+c被按下)
# NameError:使用一个还未被赋予对象的变量
# SytaxError:python代码非法，代码不能编译
# TypeError:传入对象类型与要求的不相符
# ValueError:传入一个调用者不期望的值

#异常处理的最终目的：让程序在有异常时，仍能够正常运行
# try:可能引发异常现象的代码，不确定是否能够正常执行的代码
# except 异常类型:出现异常现象的处理代码，出现对应异常时执行的代码
#格式一：try-except
try:
    print(a)
except:   #没有指定异常种类，默认基类异常
    print('出现错误')
b=10
print(b)
#万能异常Exception
try:
    print(a)
except NameError as e:  #指定捕获异常类型为NameError,取别名为e
    print('出现错误')
    print(e)   #打印错误原因
try:
    print(a)
except Exception as e:  #万能异常Exception可以捕获任意异常，在无法预期异常类型的情况下
    print(e)
#多分支异常
try:
    print(a)
except IndexError as e:
    print(e)
except KeyError as e:
    print(e)
except NameError as e:
    print(e)
#匹配多个异常错误，逐个排查对应
#格式二：try-except-else
# else:try代码块结束后运行的代码，即没有发生异常时执行的代码
dic={'name':'zs'}
try:
    print(dic['age'])
except Exception as e:
    print(e)     #对于字典缺失的键名，KeyError会直接显示缺失的键名
else:
    print('没有捕获到异常')
dic={'name':'zs'}
try:
    print(dic['name'])
except Exception as e:
    print(e)
else:
    print('没有捕获到异常')
#格式三：try-except(可以没有)-finally
# finally:在try代码结束后运行的代码，无论是否有异常都会执行
try:
    print(a)
except Exception as e:
    print(e)
finally:
    print('hhh')
#格式四：try-except-else-finally
# try必须有，except和finally二选一，else可以有
try:
    n=int(input('请输入一个整数：'))
    print(10/n)
except Exception as e:
    print(e)
else:
    print('没有异常')
finally:
    print('有无异常都执行')

#异常传递:当函数/方法执行出现异常，会将异常传递给函数/方法的调用一方
#        如果传递到主程序，仍然没有异常处理，程序才会被终止
#在主函数中设置异常捕获机制，来规避异常传递
def funa(): #相当于子函数
    return int(input("请输入整数："))
def funb(): #相当于主函数
    return funa()
try:          #在主函数中设置异常捕获
    print(funb())
except Exception as e:
    print('错误：%s'%e)

#抛出自定义异常(自定义异常)raise
#步骤：1、创建一个Exception('xxx')对象,xxx---异常提示信息
#     2、raise抛出这个对象(异常对象)
def func():
    print('哈哈哈，笑死我了')
    # raise Exception('抛出异常')
    print('chx')  #抛出异常后，后面的代码不会继续执行
func()
#用户输入密码，判断密码长度是否大于等于6，如果输入长度不足6位，就抛出异常并捕获该异常
#需求：密码长度不足就报异常
def login():
    pwd=input('请输入密码：')
    if len(pwd)>=6:
        return '密码输入成功'
    e=Exception('长度不足六位，密码输入失败')
    raise e
try:
    print(login())
except Exception as e:  #这个Exception和函数里定义的是同一个，但e不是同一个
    print(e)









