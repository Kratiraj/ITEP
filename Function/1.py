def f1():
    print("F1.called")
    def f2():
        print("F1.called")

        def f3():
            print("F1.called")
        return f3
    return f2

x=f1()()()
print(x)
