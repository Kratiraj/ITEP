class cal_time:

    def __init__(self,hour,min,sec):
        self.__hour = hour
        self.__min  = min
        self.__sec = sec

    def add(self,t2,t3):
        temp=cal_time(0,0,0)
        temp.__hour = self.__hour + t2.__hour+ t3.__hour
        temp.__min = self.__min + t2.__min + t3.__min
        temp.__sec = self.__sec + t2.__sec+ t3.__sec


        if temp.__min>=60:
            temp.__hour +=1
            temp.__min -=60

        if temp.__sec>=60:
            temp.__min+=1
            temp.__sec -=60

        if temp.__min>=120:
                temp.__hour +=2
                temp.__min -=120

        if temp.__sec>=120:
            temp.__min+=2
            temp.__sec -=120


        return temp
    def display(self):
        print(f"{self.__hour}hr {self.__min}min {self.__sec}sec")





t1 = cal_time(2,17,48)
t2 = cal_time(1,48,20)
t3=cal_time(3,1,37)
t4=t1.add(t2,t3)
t1.display()
t2.display()
t3.display()
t4.display()
