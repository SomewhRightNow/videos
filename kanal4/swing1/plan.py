"""Çekim planı: ad, kamera, videoda başlangıç, fizik başlangıç, süre (sn), ek. Fizik gerçek zamanlı; kesmelerde atlar."""
FPS=24
P=[('a','pov',0.,1.6,2.6),('b','dis1',2.6,4.2,2.3),('c','ayk',4.9,6.5,1.7),('d','pov',6.6,8.2,2.9),('e','dis4',9.5,10.6,1.2),('f','pov',10.7,11.7,2.6),('g','dis2',13.3,15.,2.7),('h','dis5',16.,18.6,2.1),('l','ayk2',18.1,20.55,1.5),('i','dis6',19.6,22.9,2.2),('j','pov',21.8,30.2,2.0),('k','pov',23.8,38.73,2.5)]
SON=26.3; EK='{"egim":45,"t":1.6,"son":40.13}'
if __name__=='__main__':
    for a,c,v,f,s in P: print(a,c,f,f+s+.05)
