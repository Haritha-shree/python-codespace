
b=500
PIN=1234
chances=3
print('****Welcome to SBI****')
while chances>=0:
   x=int(input('Enter PIN number:'))    
   if x==PIN:
      print('****Login Succesful****')
      x==int(input('Press 1 to continue:'))
   if x==1:
      print('1.check balance')
      print('2.withdraw amount')
      print('3.exit')
      d=int(input('Enter your choice:'))
      if d=1:
         print('your balance is:')
         print(b)
      elif d==2:
         w=int(input('Enter amount to withdraw:'))
         if w<b:
           print('wihdraw successful')
           b=b-w
         else:
           print('insufficient funds')
      else:
         print('****successfully logged out')
 else:
   print('***Invalid password***')
   chances=chances-1
   if chances==0:
      print('****account blocked****')
      break


 