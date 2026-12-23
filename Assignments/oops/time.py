
class time:

    def __init__(self,hr,min,sec):
        self.__hr=hr
        self.__min=min
        self.__sec=sec

    def add(self,other,third):
        tr=time(0,0,0)
        tr.__hr=self.__hr+other.__hr+third.__hr
        tr.__min=self.__min+other.__min+third.__min
        tr.__sec=self.__sec+other.__sec+third.__sec

        b=int(tr.__sec/60)
        tr.__sec=tr.__sec%60
        tr.__min+=b

        c=int(tr.__min/60)
        tr.__min=tr.__min%60
        tr.__hr+=c
        return tr
        
        


        
    def display(self):
        print(self.__hr,"hr",self.__min,"min",self.__sec,"sec")

        

        
        
        



t1=time(1,57,59)
t2=time(2,59,59)
t3=time(1,59,59)
t4=t1.add(t2,t3)
t4.display()
