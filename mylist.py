import ctypes
class MeraList:
    def __init__(self):
        self.size=1
        self.n=0
        self.A=self.create_array(self.size)
    def create_array(self,capacity):
        return (capacity*ctypes.py_object)()
    def __len__(self):
        return self.n
    def append(self,item):
        if self.n==self.size:
            self.resize(self.size+8)
        self.A[self.n]=item
        self.n=self.n+1
    def resize(self,new_capacity):
        b=self.create_array(new_capacity)
        for i in range(self.n):
            b[i]=self.A[i]
        self.size=new_capacity
        self.A=b
    def __str__(self):
        st=""
        for i in range(self.n):
            st=st+str(self.A[i])+","
        return "["+st[:-1]+"]"


l=MeraList()
print(len(l))
print(l)
l.append(1)
l.append(2)
l.append("hello")
print(len(l))
print(l)