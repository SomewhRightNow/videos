K={'ikiz':dict(bas=('BORN SECOND.','STILL OLDER?'),soru='Why does the paperwork say the second-born twin came first?',s=[
 "This twin was born second. So why does the paperwork say he came first?",
 "It's not a mistake. And nobody mixed up the babies.",
 "His brother arrived at one thirty-nine in the morning.",
 "He followed thirty-one minutes later. So that should be ten past two.",
 "But the official time is one ten.",
 "On paper, he was born twenty-nine minutes before the brother who beat him.",
 "So what happened in between?",
 "It was the one night in November when the clocks go back.",
 "At two a.m., it was suddenly one a.m. again.",
 "So which one is the big brother?"])}
if __name__=='__main__': print(sum(len(x.split()) for x in K['ikiz']['s']))
