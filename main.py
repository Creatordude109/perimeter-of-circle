import math

class Circle:
 def __init__(self,r):
  if r<=0: raise ValueError("Radius positive")
  self.r=r
 def area(self): return math.pi*self.r*self.r
 def perimeter(self): return 2*math.pi*self.r

class Rectangle:
 def __init__(self,w,h):
  if w<=0 or h<=0: raise ValueError("Positive")
  self.w,self.h=w,h
 def area(self): return self.w*self.h
 def perimeter(self): return 2*(self.w+self.h)

class Triangle:
 def __init__(self,a,b,c):
  if a<=0 or b<=0 or c<=0 or a+b<=c or a+c<=b or b+c<=a: raise ValueError("Invalid")
  self.a,self.b,self.c=a,b,c
 def perimeter(self): return self.a+self.b+self.c
 def area(self):
  s=self.perimeter()/2
  return math.sqrt(s*(s-self.a)*(s-self.b)*(s-self.c))

def ask(m):
 while True:
  try: return float(input(m))
  except ValueError: print("Enter number")

def main():
 opts={"1":(Circle,["radius"]),"2":(Rectangle,["width","height"]),"3":(Triangle,["a","b","c"])}
 while True:
  print("\n1.Circle 2.Rectangle 3.Triangle 4.Exit")
  c=input("Choice: ").strip()
  if c=="4": break
  if c in opts:
   cls,labels=opts[c]
   try:
    s=cls(*(ask(f"{l}: ") for l in labels))
    print(f"\n{cls.__name__}\nArea: {s.area():.2f}\nPerimeter: {s.perimeter():.2f}")
   except ValueError as e: print("Error:",e)
  else: print("Choose 1-4")

if __name__=="__main__": main()
