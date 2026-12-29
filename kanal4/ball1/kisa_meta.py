# ball1 dikey kisalar: YouTube Shorts (9 dil) + Instagram Reels metni -> /dev/shm/ball/cikti/KUNYE_kisalar.txt + kisa_meta.json
import json
O='/dev/shm/ball/cikti/'
CR={'dugum':'3D scenes: The World Amazes (workshop light and leather textures: Poly Haven, CC0). Music: "Comfortable Mystery" Kevin MacLeod (incompetech.com), licensed under CC BY 4.0. Narration uses an AI-generated voice.',
    'tabela':'3D scenes: The World Amazes (Poly Haven light and textures, CC0). Real footage: Mixkit. Petition: UK Government and Parliament, no. 202305. Music: "Mesmerize" Kevin MacLeod (incompetech.com), licensed under CC BY 4.0. Narration uses an AI-generated voice.'}
M={'dugum':{
 'en':("You Will Never Find Where This Football Ends 👀","An old football is sewn from the inside. So how does anybody close the last hole from the outside? Watch the thread. The full story is on the channel."),
 'tr':("Bu Topun Nerede Bittiğini Asla Bulamazsın 👀","Eski futbol topu içeriden dikilir. Peki son delik dışarıdan nasıl kapanıyor? İpi izle. Hikâyenin tamamı kanalda."),
 'pt':("Você Nunca Vai Achar Onde Esta Bola Termina 👀","Uma bola antiga é costurada por dentro. Então como fecham o último buraco por fora? Olhe a linha. A história completa está no canal."),
 'es':("Nunca Encontrarás Dónde Termina Este Balón 👀","Un balón antiguo se cose por dentro. ¿Cómo cierran entonces el último agujero desde fuera? Mira el hilo. La historia completa está en el canal."),
 'de':("Du Findest Nie, Wo Dieser Ball Endet 👀","Ein alter Fußball wird von innen genäht. Wie schließt man dann das letzte Loch von außen? Achte auf den Faden. Die ganze Geschichte gibt es auf dem Kanal."),
 'fr':("Tu Ne Trouveras Jamais Où Ce Ballon Se Termine 👀","Un vieux ballon se coud de l'intérieur. Alors comment ferme-t-on le dernier trou de l'extérieur ? Regarde le fil. L'histoire complète est sur la chaîne."),
 'id':("Kamu Tidak Akan Pernah Menemukan Ujung Bola Ini 👀","Bola tua dijahit dari dalam. Lalu bagaimana lubang terakhirnya ditutup dari luar? Perhatikan benangnya. Kisah lengkapnya ada di kanal."),
 'hi':("यह गेंद कहाँ ख़त्म होती है, आप कभी नहीं ढूँढ पाएँगे 👀","पुरानी फ़ुटबॉल अंदर से सिली जाती है। तो आख़िरी छेद बाहर से कैसे बंद होता है? धागे पर नज़र रखिए। पूरी कहानी चैनल पर है।"),
 'ar':("لن تجد أبدًا أين تنتهي هذه الكرة 👀","الكرة القديمة تُخاط من الداخل. فكيف يُغلق الثقب الأخير من الخارج؟ راقب الخيط. القصة كاملة على القناة.")},
'tabela':{
 'en':("This Football Can't Exist. So Why Is It on Britain's Road Signs? 🤔","Britain's road signs show a football that is mathematically impossible. Thousands of people asked the government to fix it. The answer they got is wonderful."),
 'tr':("Bu Top Var Olamaz. Peki Neden İngiltere'nin Yol Levhalarında O Var? 🤔","İngiltere'deki yol levhalarında matematiksel olarak imkânsız bir futbol topu var. Binlerce kişi düzeltilsin diye imza verdi. Aldıkları cevap müthiş."),
 'pt':("Esta Bola Não Pode Existir. Por Que Está nas Placas Britânicas? 🤔","As placas britânicas mostram uma bola matematicamente impossível. Milhares de pessoas pediram a correção. A resposta do governo é maravilhosa."),
 'es':("Este Balón No Puede Existir. ¿Por Qué Está en las Señales Británicas? 🤔","Las señales británicas muestran un balón matemáticamente imposible. Miles de personas pidieron corregirlo. La respuesta del gobierno es maravillosa."),
 'de':("Diesen Ball Kann Es Nicht Geben. Warum Ist Er auf Britischen Schildern? 🤔","Britische Straßenschilder zeigen einen mathematisch unmöglichen Fußball. Tausende baten die Regierung um eine Korrektur. Die Antwort ist herrlich."),
 'fr':("Ce Ballon Ne Peut Pas Exister. Pourquoi Est-il sur les Panneaux Britanniques ? 🤔","Les panneaux britanniques montrent un ballon mathématiquement impossible. Des milliers de gens ont demandé une correction. La réponse du gouvernement est savoureuse."),
 'id':("Bola Ini Tidak Mungkin Ada. Kenapa Ada di Rambu Jalan Inggris? 🤔","Rambu jalan di Inggris menampilkan bola yang mustahil secara matematika. Ribuan orang meminta diperbaiki. Jawaban pemerintahnya luar biasa."),
 'hi':("यह गेंद हो ही नहीं सकती। फिर ब्रिटेन के सड़क चिह्नों पर क्यों है? 🤔","ब्रिटेन के सड़क चिह्नों पर ऐसी फ़ुटबॉल है जो गणित के हिसाब से नामुमकिन है। हज़ारों लोगों ने इसे ठीक करने को कहा। सरकार का जवाब मज़ेदार था।"),
 'ar':("هذه الكرة لا يمكن أن توجد. فلماذا هي على لوحات الطرق البريطانية؟ 🤔","لوحات الطرق البريطانية تعرض كرة مستحيلة رياضيًا. طالب الآلاف بتصحيحها، وكان رد الحكومة رائعًا.")}}
HT={'dugum':'#Shorts #football #howitsmade #soccer #satisfying','tabela':'#Shorts #football #math #geometry #soccer'}
TG={'dugum':'how footballs are made, hidden knot, last stitch, ladder stitch, hand stitched football, soccer ball, football history, satisfying, how its made, futbol topu nasıl yapılır, como é feita a bola, cómo se hace un balón','tabela':'football road sign, impossible football, hexagons, pentagons, geometry, uk petition, soccer ball math, truncated icosahedron, fun facts, imkansız top, bola impossível, balón imposible'}
IG={'dugum':"Pick up an old football and try to find where it ends. 👀 You can't. The last stitch is hidden somewhere nobody ever looks.\n\nWould you have figured it out?\n\n#football #soccer #howitsmade #satisfying #craft #didyouknow #history #sewing #blender3d #theworldamazes",
    'tabela':"This football can't exist. It's still on road signs all over Britain. 🤔 22,000 people asked the government to fix it, and the reply is the best part.\n\nWhat other sign near you is wrong?\n\n#football #math #geometry #uk #funfacts #didyouknow #soccer #hexagon #blender3d #theworldamazes"}
LOC={'pt':'pt-BR'}; J={}; txt=''
for a in M:
    J[a]=dict(loc={LOC.get(k,k):dict(title=t,description=f'{d}\n\n{HT[a]}\n\n{CR[a]}') for k,(t,d) in M[a].items()},tags=[x.strip() for x in TG[a].split(',')],cat='28',ig=IG[a])
    for x,y in (('es','es-US'),('de','de-DE'),('fr','fr-FR')): J[a]['loc'][y]=dict(J[a]['loc'][x])
    for k,v in J[a]['loc'].items(): assert len(v['title'])<=100,(k,len(v['title']))
    assert len(TG[a])<=450; e=J[a]['loc']['en']; txt+=f"===== KISA VIDEO: {a} =====\n\nBAŞLIK (EN)\n{e['title']}\n\nAÇIKLAMA (EN)\n{e['description']}\n\nEtiketler (YouTube tags):\n{TG[a]}\n\nINSTAGRAM REELS METNİ\n{IG[a]}\n\n"+''.join(f"[{k}] {v['title']}\n{v['description'].split(chr(10))[0]}\n\n" for k,v in J[a]['loc'].items() if k not in('en','es-US','de-DE','fr-FR'))+'\n'
json.dump(J,open(O+'kisa_meta.json','w'),ensure_ascii=False,indent=1); open(O+'KUNYE_kisalar.txt','w').write(txt); print('ok',len(txt))
