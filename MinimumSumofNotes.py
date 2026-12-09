n=int(input("enter the amount:"))
#division modulus 100
c100=n//100
n=n%100
#division modulus 50
c50=n//50
n=n%50
#division modulus 20
c20=n//20
n=n%20
#division modulus 10
c10=n//10
n=n%10
#division modulus 5
c5=n//5
n=n%5
#division modulus 2
c2=n//2
n=n%2
#division modulus 1
c1=n//1
n=n%1
total_notes=c100+c50+c20+c10+c5+c2+c1
print("total number of notes needed(minimum):",total_notes)
