import sys

if len (sys.argv) <2:
   print("sage: python scores.py <scorely scorear--")
else:
    Scores= [float(x) for x in sys.argv[1:]]
    average = sum(scores) / len(scores) 
    print ("Scores:", Scores)
    print("Average:", average)
if  average>=50:
    print("Result:pass")
else:
      print("Result:fail") 