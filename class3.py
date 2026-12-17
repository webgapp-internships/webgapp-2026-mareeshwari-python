class student:
     def __init__(self, name, mark):
        self.name = name
        self.mark = mark
      

     def  display(self):
       i = 1
       while i <= 1:
         maths = int(input(f"enter your maths mark{i}:"))
         science = int(input(f"enter your science mark{i}:"))
         social = int(input(f"enter your social mark{i}:"))
         self.mark.append(maths)
         self.mark.append(science)
         self.mark.append(social)
         i += 1
     def result(self):
       maths = self.mark[0]
       science = self.mark[1]
       social = self.mark[2]
       total_mark = maths + science + social
       print("total mark is:", total_mark)
       if avg <= 500:
             if maths>= 50 and science >= 50 and social >= 50:
                 print(self.name, "pass")
             else:
                  print(self.name, "fail")
       else:
          print("invalid mark")
name = input("enter your name:") 
mark = []

mareesh = student(name, mark)
mareesh.display()
mareesh.result()

    
       
        
         
            
        