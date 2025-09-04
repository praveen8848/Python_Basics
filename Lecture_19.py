# Break and Continue
# Break Make it to exit the loop
# Continue make it exit the concurrent iteration

for i in range(12):
  if(i%2 ==0):
    print("Continue skips the current iteration")
    continue
  print(i)
  if(i%9 ==0):
    print("Break out of the loop")
    break