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
    def __getitem__(self,index):
        if isinstance(index,slice):
            start=index.start
            stop=index.stop
            if start is None:
                start=0
            if stop is None:
                stop=self.n
            if start<0 :
                start=self.n+start
            if stop<0:
                stop=self.n+stop
            l=MeraList()
            for i in range(start,stop):
                l.append(self.A[i])
            return l

        if index>self.n-1:
            raise IndexError("index out of range")
        elif index<0:
            if self.n+index>=0:
                return(self.A[self.n+index])
            raise IndexError("invalid index")
        else:
            return self.A[index]
    def pop(self):
        if self.n!=0:
            s=self.A[self.n-1]
            self.n=self.n-1
            return s
        else:
            raise IndexError("nothing to pop")
    def clear(self):
        self.n=0
        self.size=1
        self.A=self.create_array(self.size)
    def find(self,element):
        for i in range(self.n):
            if self.A[i]==element:
                return i
        return -1
    def insert(self,item,index):
            if index<0 or index>self.n:
                raise IndexError
            if self.n==self.size:
                self.resize(self.size+8)
            for i in range(self.n,index,-1):
                self.A[i]=self.A[i-1]
            self.A[index]=item
            self.n=self.n+1
    def __delitem__(self,index):
        if index<0 or index>=self.n:
                raise IndexError
        for i in range(index,self.n-1):
            self.A[i]=self.A[i+1]
        self.n=self.n-1
    def remove(self,item):
        i=self.find(item)
        if i==-1:
            raise ValueError("element not found")

        self.__delitem__(i)
    def min(self):
        if self.n==0:
            raise ValueError("empty list")
        mini=self.A[0]
        for i in range(1,self.n):
            if self.A[i]<mini:
                mini=self.A[i]
        
        return mini
    def max(self):
        if self.n==0:
            raise ValueError("empty list")
        maxi=self.A[0]
        for i in range(1,self.n):
            if self.A[i]>maxi:
                maxi=self.A[i]
        
        return maxi
    def sum(self):
        summ=0
        for i in range(self.n):
            summ=summ+self.A[i]
        return summ
    def sort(self):
        for j in range(self.n):
            for i in range(1,self.n-j):
                if self.A[i]<self.A[i-1]:
                    s=self.A[i]
                    self.A[i]=self.A[i-1] 
                    self.A[i-1]=s
    def __add__(self,other):
        l=MeraList()
        for i in range(self.n):
            l.append(self.A[i])
        for j in range(other.n):
            l.append(other.A[j])
        return l
    def extend(self,other):
        for i in range(other.n):
            self.append(other.A[i])
    def merge(self,other):
        c=self+other
        c.sort()
        return c






              





