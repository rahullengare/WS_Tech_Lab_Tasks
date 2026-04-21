class emp:
    empid = 1200

    def __init__(self, name, sal):
        emp.empid = self.getid()
        self.name = name
        self.sal = sal

    def display(self):
        print(f"Emp ID:",self.empid,
              "\nName:",self.name,"Salary:",self.sal)
        # print(self.name)
        # print(self.sal)
        # print(emp.empid)

    def getid(self):
        emp.empid += 1 
        return emp.empid

class manager(emp):
    # mSal = None
    def __init__(self, name, sal):
        super().__init__(name, sal)
        self.mSal = self.calSal()
    
    def calSal(self):
        allowance = 100
        self.mSal = self.sal + allowance
        return self.mSal
    
    def display(self):
        print(f"Manager ID:",self.empid,
              "\nName:",self.name,"Salary:",self.mSal)

e1 = emp('Rahul', 2000)
e1.display()
e2 = emp('Ram', 2000)
e2.display()

m1 = manager('aniket', 2000)
m1.display()

