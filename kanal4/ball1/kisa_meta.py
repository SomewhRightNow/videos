# ball1 dikey kisalar: YouTube Shorts (9 dil) + Instagram Reels metni -> /dev/shm/ball/cikti/KUNYE_kisalar.txt + kisa_meta.json
import json
O='/dev/shm/ball/cikti/'
CR={'dugum':'3D scenes: The World Amazes (workshop light and leather textures: Poly Haven, CC0). Music: "Comfortable Mystery" Kevin MacLeod (incompetech.com), licensed under CC BY 4.0. Narration uses an AI-generated voice.',
    'tabela':'3D scenes: The World Amazes (Poly Haven light and textures, CC0). Real footage: Mixkit. Petition: UK Government and Parliament, no. 202305. Music: "Mesmerize" Kevin MacLeod (incompetech.com), licensed under CC BY 4.0. Narration uses an AI-generated voice.'}
M={'dugum':{
 'en':("This Is How a Football Is Made. But How Do They Close the Last Hole? 👀","An old football is sewn from the inside. So how does anybody close the last hole from the outside? Watch the thread. The full story is on the channel."),
 'tr':("Futbol Topu İşte Böyle Yapılıyor. Peki Son Delik Nasıl Kapanıyor? 👀","Eski futbol topu içeriden dikilir. Peki son delik dışarıdan nasıl kapanıyor? İpi izle. Hikâyenin tamamı kanalda."),
 'pt':("É Assim Que Se Faz uma Bola de Futebol. Mas Como Fecham o Último Buraco? 👀","Uma bola antiga é costurada por dentro. Então como fecham o último buraco por fora? Olhe a linha. A história completa está no canal."),
 'es':("Así Se Hace un Balón de Fútbol. Pero ¿Cómo Cierran el Último Agujero? 👀","Un balón antiguo se cose por dentro. ¿Cómo cierran entonces el último agujero desde fuera? Mira el hilo. La historia completa está en el canal."),
 'de':("So Wird ein Fußball Gemacht. Aber Wie Schließt Man das Letzte Loch? 👀","Ein alter Fußball wird von innen genäht. Wie schließt man dann das letzte Loch von außen? Achte auf den Faden. Die ganze Geschichte gibt es auf dem Kanal."),
 'fr':("Voici Comment On Fabrique un Ballon de Foot. Mais Comment Ferme-t-on le Dernier Trou ? 👀","Un vieux ballon se coud de l'intérieur. Alors comment ferme-t-on le dernier trou de l'extérieur ? Regarde le fil. L'histoire complète est sur la chaîne."),
 'id':("Beginilah Bola Sepak Dibuat. Tapi Bagaimana Lubang Terakhirnya Ditutup? 👀","Bola tua dijahit dari dalam. Lalu bagaimana lubang terakhirnya ditutup dari luar? Perhatikan benangnya. Kisah lengkapnya ada di kanal."),
 'hi':("फ़ुटबॉल ऐसे बनती है। लेकिन आख़िरी छेद कैसे बंद होता है? 👀","पुरानी फ़ुटबॉल अंदर से सिली जाती है। तो आख़िरी छेद बाहर से कैसे बंद होता है? धागे पर नज़र रखिए। पूरी कहानी चैनल पर है।"),
 'ar':("هكذا تُصنع كرة القدم. لكن كيف يُغلق الثقب الأخير؟ 👀","الكرة القديمة تُخاط من الداخل. فكيف يُغلق الثقب الأخير من الخارج؟ راقب الخيط. القصة كاملة على القناة.")},
'tabela':{
 'en':("Something Is Wrong With This Road Sign. Can You See It? 👀","More than 22,000 people asked the British government to fix one small mistake on a road sign. Look at it before the answer comes. And wait for the government's reply."),
 'tr':("Bu Yol Levhasında Bir Hata Var. Görebiliyor musun? 👀","22 binden fazla kişi İngiltere hükümetinden bir yol levhasındaki küçük hatayı düzeltmesini istedi. Cevap gelmeden önce levhaya iyi bak. Hükümetin yanıtını da bekle."),
 'pt':("Há um Erro Nesta Placa. Você Consegue Ver? 👀","Mais de 22 mil pessoas pediram ao governo britânico que corrigisse um pequeno erro em uma placa. Olhe bem antes da resposta. E espere pela resposta do governo."),
 'es':("Hay un Error en Esta Señal. ¿Puedes Verlo? 👀","Más de 22.000 personas pidieron al gobierno británico corregir un pequeño error en una señal. Mírala bien antes de la respuesta. Y espera a lo que contestó el gobierno."),
 'de':("Mit Diesem Schild Stimmt Etwas Nicht. Siehst Du Es? 👀","Mehr als 22.000 Menschen baten die britische Regierung, einen kleinen Fehler auf einem Schild zu korrigieren. Schau genau hin, bevor die Lösung kommt. Und warte auf die Antwort der Regierung."),
 'fr':("Il Y A une Erreur sur Ce Panneau. Tu la Vois ? 👀","Plus de 22 000 personnes ont demandé au gouvernement britannique de corriger une petite erreur sur un panneau. Regarde bien avant la réponse. Et attends celle du gouvernement."),
 'id':("Ada yang Salah di Rambu Ini. Kamu Bisa Melihatnya? 👀","Lebih dari 22.000 orang meminta pemerintah Inggris memperbaiki satu kesalahan kecil di rambu jalan. Perhatikan baik-baik sebelum jawabannya muncul. Dan tunggu balasan pemerintahnya."),
 'hi':("इस सड़क चिह्न में एक ग़लती है। क्या आपको दिखी? 👀","22,000 से ज़्यादा लोगों ने ब्रिटिश सरकार से सड़क चिह्न की एक छोटी ग़लती ठीक करने को कहा। जवाब आने से पहले ध्यान से देखिए। और सरकार के जवाब का इंतज़ार कीजिए।"),
 'ar':("هناك خطأ في هذه اللوحة. هل تراه؟ 👀","طلب أكثر من 22 ألف شخص من الحكومة البريطانية تصحيح خطأ صغير في لوحة طريق. دقّق النظر قبل أن يظهر الجواب. وانتظر رد الحكومة.")}}
HT={'dugum':'#Shorts #football #howitsmade #soccer #satisfying','tabela':'#Shorts #football #math #geometry #soccer'}
TG={'dugum':'how footballs are made, hidden knot, last stitch, ladder stitch, hand stitched football, soccer ball, football history, satisfying, how its made, futbol topu nasıl yapılır, como é feita a bola, cómo se hace un balón','tabela':'football road sign, impossible football, hexagons, pentagons, geometry, uk petition, soccer ball math, truncated icosahedron, fun facts, imkansız top, bola impossível, balón imposible'}
IG={'dugum':"Pick up an old football and try to find where it ends. 👀 You can't. The last stitch is hidden somewhere nobody ever looks.\n\nWould you have figured it out?\n\n#football #soccer #howitsmade #satisfying #craft #didyouknow #history #sewing #blender3d #theworldamazes",
    'tabela':"There's a mistake on this road sign. 👀 More than 22,000 people asked the government to fix it. Can you see it before the answer comes?\n\nWhat other sign near you is wrong?\n\n#football #math #geometry #uk #funfacts #didyouknow #soccer #hexagon #blender3d #theworldamazes"}
FF={'en':'The full film is on the channel: ','tr':'Filmin tamamı kanalda: ','pt':'O filme completo está no canal: ','es':'La película completa está en el canal: ','de':'Den ganzen Film gibt es auf dem Kanal: ','fr':'Le film complet est sur la chaîne : ','id':'Film lengkapnya ada di kanal: ','hi':'पूरी फ़िल्म चैनल पर है: ','ar':'الفيلم كاملًا على القناة: '}   # levha: uzun filmin adi
UZ={k.replace('pt-BR','pt'):v['title'] for k,v in json.load(open(__file__.replace('kisa_meta.py','meta.json')))['loc'].items()}
LOC={'pt':'pt-BR'}; J={}; txt=''
for a in M:
    J[a]=dict(loc={LOC.get(k,k):dict(title=t,description=f'{d}\n\n'+(FF[k]+UZ[k]+'\n\n' if a=='tabela' else '')+f'{HT[a]}\n\n{CR[a]}') for k,(t,d) in M[a].items()},tags=[x.strip() for x in TG[a].split(',')],cat='28',ig=IG[a])
    for x,y in (('es','es-US'),('de','de-DE'),('fr','fr-FR')): J[a]['loc'][y]=dict(J[a]['loc'][x])
    for k,v in J[a]['loc'].items(): assert len(v['title'])<=100,(k,len(v['title']))
    assert len(TG[a])<=450; e=J[a]['loc']['en']; txt+=f"===== KISA VIDEO: {a} =====\n\nBAŞLIK (EN)\n{e['title']}\n\nAÇIKLAMA (EN)\n{e['description']}\n\nEtiketler (YouTube tags):\n{TG[a]}\n\nINSTAGRAM REELS METNİ\n{IG[a]}\n\n"+''.join(f"[{k}] {v['title']}\n{v['description'].split(chr(10))[0]}\n\n" for k,v in J[a]['loc'].items() if k not in('en','es-US','de-DE','fr-FR'))+'\n'
json.dump(J,open(O+'kisa_meta.json','w'),ensure_ascii=False,indent=1); open(O+'KUNYE_kisalar.txt','w').write(txt); print('ok',len(txt))
