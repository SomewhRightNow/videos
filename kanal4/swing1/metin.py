K={'sal':dict(bas=('NO BRAKES',),soru='How fast would you hit the bottom?',s=[
 "This swing hangs from the Eiffel Tower. And it has no brakes.",
 "You're sitting two hundred and seventy meters above Paris.",
 "So how fast will you be at the bottom?",
 "With no air in the way, two hundred and sixty kilometers an hour.",
 "Down there, you feel almost three times heavier.",
 "Then, at the top, you weigh almost nothing.",
 "But here's the strange part. You didn't go one meter higher than you started.",
 "You never can. So you fall again. And again. Forever."])}
if __name__=='__main__': print(sum(len(x.split()) for x in K['sal']['s']))
