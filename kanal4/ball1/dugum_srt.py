# Kayip dugum kisasi: 9 dil altyazi -> /dev/shm/ball/cikti/srt/dugum.<dil>.srt
import re
S=[(.2,2.9),(3.1,4.5),(4.65,7.05),(7.15,12.1),(12.25,13.55),(13.65,16.75),(16.85,18.0),(18.1,20.65),(20.75,22.35),(22.45,24.4),(24.45,26.3),(26.4,30.15),(30.25,31.8),(31.85,34.3),(34.4,40.0),(40.15,42.8),(42.85,43.9),(43.95,48.0),(48.05,49.9),(50.0,54.0),(54.1,55.85),(55.9,58.3)]
T={
'en':"""This is the view from inside a football.
One hole left.
And somebody out there has to sew it shut.
But a ball like this is sewn from the inside, so their hands are on the wrong side.
And yet, they do it.
And once it's closed, you will never find the place.
One panel left.
One long thread, with a needle on each end.
And you're standing outside.
You don't sew through the top of the leather.
You go into the folded edge.
So for a moment, it looks like a rope ladder, hanging over a hole.
And then... you pull.
The whole ladder folds up.
The edges roll inwards, they meet, and every single stitch disappears down into the seam.
But hang on. There's still a knot, right?
There has to be.
And then you take something pointy, and you push the knot back through the seam.
And it's gone.
It drops into the ball, and nobody ever sees it again.
That's why you couldn't find it.
The end of the ball is on the inside.""",
'tr':"""Bir futbol topunun içinden bakıyorsun.
Tek bir delik kaldı.
Ve dışarıda birinin onu dikip kapatması gerekiyor.
Ama böyle bir top içeriden dikilir, yani elleri yanlış tarafta.
Yine de başarıyorlar.
Ve kapandıktan sonra o yeri asla bulamazsın.
Tek bir parça kaldı.
Uzun bir ip, iki ucunda da birer iğne.
Ve sen dışarıdasın.
Derinin üstünden dikmezsin.
Katlanmış kenarın içine girersin.
Bir an için, deliğin üstünde asılı bir ip merdivene benzer.
Ve sonra... çekersin.
Bütün merdiven katlanır.
Kenarlar içe kıvrılır, birleşir ve her bir dikiş aradaki çizgide kaybolur.
Ama dur. Hâlâ bir düğüm var, değil mi?
Olmak zorunda.
Sonra sivri bir şey alır, düğümü dikişin arasından içeri itersin.
Ve yok olur.
Topun içine düşer ve onu bir daha kimse görmez.
Bu yüzden bulamadın.
Topun sonu içeride.""",
'pt-BR':"""Esta é a vista de dentro de uma bola de futebol.
Falta só um buraco.
E alguém lá fora precisa costurá-lo.
Mas uma bola assim é costurada por dentro, então as mãos estão do lado errado.
E mesmo assim, conseguem.
E depois de fechada, você nunca vai achar o lugar.
Falta só um gomo.
Uma linha comprida, com uma agulha em cada ponta.
E você está do lado de fora.
Você não costura por cima do couro.
Você entra na borda dobrada.
Por um momento, parece uma escada de corda pendurada sobre um buraco.
E então... você puxa.
A escada inteira se fecha.
As bordas dobram para dentro, se encontram, e cada ponto desaparece dentro da costura.
Mas espera. Ainda tem um nó, certo?
Tem que ter.
Aí você pega algo pontudo e empurra o nó de volta pela costura.
E ele some.
Ele cai dentro da bola, e ninguém nunca mais o vê.
É por isso que você não conseguia achar.
O fim da bola está do lado de dentro.""",
'es':"""Esta es la vista desde dentro de un balón.
Queda un solo agujero.
Y alguien ahí fuera tiene que coserlo.
Pero un balón así se cose por dentro, así que sus manos están en el lado equivocado.
Y aun así, lo consiguen.
Y una vez cerrado, nunca encontrarás el lugar.
Queda un solo panel.
Un hilo largo, con una aguja en cada extremo.
Y tú estás fuera.
No se cose por encima del cuero.
Se entra por el borde doblado.
Por un momento, parece una escalera de cuerda colgando sobre un agujero.
Y entonces... tiras.
Toda la escalera se pliega.
Los bordes se doblan hacia dentro, se juntan, y cada puntada desaparece dentro de la costura.
Pero espera. Todavía queda un nudo, ¿no?
Tiene que haberlo.
Entonces tomas algo puntiagudo y empujas el nudo a través de la costura.
Y desaparece.
Cae dentro del balón, y nadie vuelve a verlo jamás.
Por eso no podías encontrarlo.
El final del balón está por dentro.""",
'de':"""Das ist der Blick aus dem Inneren eines Fußballs.
Nur noch ein Loch.
Und jemand da draußen muss es zunähen.
Aber so ein Ball wird von innen genäht, die Hände sind also auf der falschen Seite.
Und trotzdem gelingt es.
Und ist er einmal zu, findest du die Stelle nie wieder.
Nur noch ein Lederstück.
Ein langer Faden, mit einer Nadel an jedem Ende.
Und du stehst draußen.
Man näht nicht durch die Oberseite des Leders.
Man sticht in die umgeklappte Kante.
Einen Moment lang sieht es aus wie eine Strickleiter über einem Loch.
Und dann... ziehst du.
Die ganze Leiter klappt zusammen.
Die Kanten rollen nach innen, treffen sich, und jeder einzelne Stich verschwindet in der Naht.
Aber Moment. Da ist doch noch ein Knoten, oder?
Es muss einen geben.
Dann nimmst du etwas Spitzes und schiebst den Knoten durch die Naht nach innen.
Und er ist weg.
Er fällt in den Ball, und niemand sieht ihn je wieder.
Deshalb konntest du ihn nicht finden.
Das Ende des Balls liegt innen.""",
'fr':"""Voici la vue depuis l'intérieur d'un ballon.
Il reste un seul trou.
Et quelqu'un, dehors, doit le recoudre.
Mais un ballon comme ça se coud de l'intérieur : ses mains sont donc du mauvais côté.
Et pourtant, il y arrive.
Et une fois fermé, tu ne trouveras jamais l'endroit.
Il reste un seul panneau.
Un long fil, avec une aiguille à chaque bout.
Et toi, tu es dehors.
On ne coud pas à travers le dessus du cuir.
On passe dans le bord replié.
Pendant un instant, on dirait une échelle de corde suspendue au-dessus d'un trou.
Et puis... tu tires.
Toute l'échelle se replie.
Les bords roulent vers l'intérieur, se rejoignent, et chaque point disparaît dans la couture.
Mais attends. Il reste un nœud, non ?
Il y en a forcément un.
Alors tu prends un objet pointu et tu repousses le nœud à travers la couture.
Et il disparaît.
Il tombe dans le ballon, et plus personne ne le revoit.
Voilà pourquoi tu ne le trouvais pas.
La fin du ballon est à l'intérieur.""",
'id':"""Inilah pemandangan dari dalam bola sepak.
Tinggal satu lubang.
Dan seseorang di luar sana harus menjahitnya.
Tapi bola seperti ini dijahit dari dalam, jadi tangannya ada di sisi yang salah.
Namun mereka tetap berhasil.
Dan setelah tertutup, kamu takkan pernah menemukan tempatnya.
Tinggal satu panel.
Satu benang panjang, dengan jarum di kedua ujungnya.
Dan kamu berdiri di luar.
Kamu tidak menjahit menembus permukaan kulitnya.
Kamu masuk lewat tepi yang terlipat.
Sesaat, bentuknya seperti tangga tali yang tergantung di atas lubang.
Lalu... kamu tarik.
Seluruh tangga itu terlipat.
Tepinya menggulung ke dalam, bertemu, dan setiap jahitan menghilang ke dalam kampuh.
Tapi tunggu. Masih ada simpul, kan?
Pasti ada.
Lalu kamu ambil benda runcing dan mendorong simpul itu masuk lewat kampuh.
Dan simpul itu hilang.
Ia jatuh ke dalam bola, dan tak ada yang pernah melihatnya lagi.
Itulah sebabnya kamu tidak bisa menemukannya.
Ujung bola itu ada di dalam.""",
'hi':"""यह फ़ुटबॉल के अंदर से दिखने वाला नज़ारा है।
बस एक छेद बचा है।
और बाहर किसी को इसे सिलकर बंद करना है।
लेकिन ऐसी गेंद अंदर से सिली जाती है, यानी उनके हाथ ग़लत तरफ़ हैं।
फिर भी, वे कर लेते हैं।
और बंद होने के बाद, आप वह जगह कभी नहीं ढूँढ पाएँगे।
बस एक टुकड़ा बचा है।
एक लंबा धागा, जिसके दोनों सिरों पर सुई है।
और आप बाहर खड़े हैं।
चमड़े के ऊपर से सिलाई नहीं होती।
सुई मुड़े हुए किनारे के अंदर जाती है।
एक पल के लिए यह छेद के ऊपर लटकी रस्सी की सीढ़ी जैसा दिखता है।
और फिर... आप खींचते हैं।
पूरी सीढ़ी सिमट जाती है।
किनारे अंदर मुड़ते हैं, मिलते हैं, और हर टाँका सिलाई में ग़ायब हो जाता है।
लेकिन रुकिए। गाँठ तो अब भी है, है न?
होनी ही चाहिए।
फिर आप कोई नुकीली चीज़ लेते हैं और गाँठ को सिलाई के बीच से अंदर धकेल देते हैं।
और वह ग़ायब।
वह गेंद के अंदर गिर जाती है, और फिर उसे कोई नहीं देखता।
इसीलिए आप उसे ढूँढ नहीं पाए।
गेंद का अंत अंदर है।""",
'ar':"""هذا هو المشهد من داخل كرة قدم.
بقي ثقب واحد.
وعلى شخص ما في الخارج أن يخيطه.
لكن كرة كهذه تُخاط من الداخل، أي أن يديه في الجهة الخطأ.
ومع ذلك، ينجح في ذلك.
وبعد إغلاقها، لن تجد المكان أبدًا.
بقيت قطعة واحدة.
خيط طويل، وفي كل طرف إبرة.
وأنت تقف في الخارج.
لا تخيط عبر سطح الجلد.
بل تدخل في الحافة المطوية.
للحظة، يبدو الأمر كسلّم من الحبال معلّق فوق ثقب.
ثم... تسحب.
فينطوي السلّم كله.
تلتف الحواف إلى الداخل وتلتقي، وتختفي كل غرزة داخل الدرزة.
لكن مهلًا. ما زالت هناك عقدة، أليس كذلك؟
لا بد من وجودها.
ثم تأخذ شيئًا مدببًا وتدفع العقدة إلى الداخل عبر الدرزة.
فتختفي.
تسقط داخل الكرة، ولا يراها أحد مرة أخرى.
لهذا لم تتمكن من العثور عليها.
نهاية الكرة في الداخل."""}
z=lambda t:f'{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t)%60:02d},{round(t%1*1000):03d}'
if __name__=='__main__':
    for d,m in T.items():
        q=m.split('\n'); assert len(q)==len(S),(d,len(q)); s=''.join(f'{i+1}\n{z(a)} --> {z(b)}\n{x}\n\n' for i,((a,b),x) in enumerate(zip(S,q))); open(f'/dev/shm/ball/cikti/srt/dugum.{d}.srt','w').write(s.rstrip()+'\n'); print(d,len(s),'en uzun',max(map(len,q)),'harf/sn',round(max(len(x)/(b-a) for (a,b),x in zip(S,q)),1))
