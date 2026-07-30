#Instructions
#Step 1: Create the Habit Information Tuple
#Create a tuple called habit_info with different data types, such as the habit name, active status, total days, and average time.
#Step 2: Create the Weekly Habit Tuple
#Create weekly_habits with values such as 1 and 0. Use 1 for completed and 0 for missed.
#Step 3: Find the Tuple Length
#Use len(weekly_habits) to find how many days are stored in the tuple.
#step 4: Access Items with Indexing
#Use index positions such as weekly_habits[0] and weekly_habits[3] to read specific days.
#Step 5: Access a Range with Slicing
#Use slicing such as weekly_habits[0:3] and weekly_habits[5:7] to get selected parts of the tuple.
#Step 6: Show Tuple Immutability
#Do not change the tuple directly. Instead, create a new tuple by joining the old tuple with another value using the + operator.
#Step 7: Count and Compare Habit Progress
#Use count() and a loop to count completed and missed days, then print a progress message.
#Step 8: Run and Explore
#Run the program and change the habit name or weekly values. Notice how the length, slices, and final progress message change.
h_i=("soccer",True,73,30)
print(h_i)
w_h=(1,1,1,1,1,1,1)
print(w_h)
print("the total day tracked are",len(w_h))
print("day 1 status is:",w_h(0))
print("day 3 status is:",w_h(2))
f_t_d=w_h[0:3]
w_d=w_h[5:7]
w_h=w_h+1
print("after adding 1 more day we have",w_h)
cd=w_h.count(1)
ncd=w_h.count(0)
print("the completed days are",cd)
print("the missed day are",ncd)
d=0
nd=0
for i in range(0,len(w_h)):
    if w_h[i]==1:
        d+=1
else:
    nd+=1
    if d>nd:
        print("good job")
    else:
        print("try to be more consistent")


print("")
print("=========================weekly habit tracker=============================")
print("the habit name is"h_i[0])
print("the weekly record is",w_h)
print("the day of completion is",d)
print("missed dates are:"ncd)
print("============================")