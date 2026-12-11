# Object and Class Attributes Example   

class Cname:
    var = 120

obj1 = Cname()
obj2 = Cname()
print(obj1.var)  # 120
print(obj2.var)  # 120

obj1.var = 'Data-1'
Cname.var = 230
print(obj2.var, obj1.var)  # 230 Data-1

obj2.var = 'Data-2'
Cname.var = 350
obj3 = Cname()
print(obj1.var, obj2.var, obj3.var)  # Data-1 Data-2 350

class enrollment:
    def set_details(obj, name, dob, enrollment):
        obj.Name = name
        obj.DOB = dob
        obj.Enrollment = enrollment

    def get_details(obj):
        return obj.Name, obj.DOB, obj.Enrollment


student1 = enrollment()
student1.set_details("Alice", "2000-01-01", "E001")
student2 = enrollment()
student2.set_details("Bob", "2001-02-02", "E002")
print(student1.get_details())  
print(student2.get_details())  

class product:
  pcost = 100.0
  def f1(self,pc):
    print("B:",self.pcost) # 100.0
    self.pcost = pc # self.pcost =500

obj1 = product()
print("A:",obj1.pcost)   # 100.0
obj1.f1(500) # f1(obj1,500)
print("C:",obj1.pcost)   # 500
#Example
class item:
  icost = 50.0
  def f2(self,ic):
    print("D:",self.icost) # 50.0
    self.icost = ic # self.icost =200

obj2 = item()
print("E:",obj2.icost)   # 50.0
obj2.f2(200)
print("F:",obj2.icost)   # 200

