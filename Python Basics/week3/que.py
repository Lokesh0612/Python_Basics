# class A:
#     def check(self,x,y):
#         self.x=x
#         self.y=y
#     def check(self):
#         if self.x>self.y:
#             return 'yes'
#         elif self.x<self.y:
#             return 'no'
#         else:
#             return 'not applicable'
# obj1 = A(1,2)
# obj2 = A(2,3)
# print(obj1.check())


class B:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __eq__(self,o2):
        if self.x==self.o2:
            return