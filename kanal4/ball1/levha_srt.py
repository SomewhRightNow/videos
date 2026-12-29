# Levha kisasi (kisa_tabela): 9 dil altyazi -> srt/levha.<dil>.srt  (zamanlar yuklenen dosyanin ses dokumunden)
import os
S=[(.2,2.85),(3.45,6.7),(7.3,8.9),(9.15,10.3),(10.5,12.2),(12.45,15.4),(15.6,17.0),(17.1,18.7),(18.95,21.5),(21.6,26.25),(26.35,29.8),(30.1,31.1),(31.2,32.3),(32.4,34.4),(34.6,36.2),(36.35,37.6),(37.85,42.3)]
T={
'en':"""There's something wrong with this British road sign.
More than twenty-two thousand people signed a petition to fix it.
Can you see it?
Look at the ball.
It's made only of hexagons.
And a ball made only of hexagons can't exist.
Not because it's hard.
Because it's impossible.
Six-sided pieces lie perfectly flat.
You could tile your whole bathroom with them, and it would never, ever curl up into a ball.
To make it close, you need exactly twelve pentagons.
Not eleven.
Not thirteen. Twelve.
So, did the government fix it?
The government said no.
And I love this.
They wrote that the purpose of a traffic sign is not to raise awareness of geometry.""",
'tr':"""Bu İngiliz yol levhasında bir hata var.
Düzeltilsin diye 22 binden fazla kişi imza verdi.
Görebiliyor musun?
Topa bak.
Sadece altıgenlerden yapılmış.
Ve sadece altıgenden yapılmış bir top var olamaz.
Zor olduğu için değil.
İmkânsız olduğu için.
Altıgenler dümdüz yan yana durur.
Bütün banyonu onlarla kaplayabilirsin ama asla kıvrılıp top olmaz.
Kapanması için tam on iki beşgen gerekir.
On bir değil.
On üç değil. On iki.
Peki hükûmet bunu düzeltti mi?
Hükûmet hayır dedi.
Ve buna bayılıyorum.
Trafik levhasının amacı geometri bilinci oluşturmak değildir, diye yazdılar.""",
'pt-BR':"""Há algo errado nesta placa britânica.
Mais de 22 mil pessoas assinaram uma petição para corrigi-la.
Você consegue ver?
Olhe para a bola.
Ela é feita só de hexágonos.
E uma bola feita só de hexágonos não pode existir.
Não porque é difícil.
Porque é impossível.
Hexágonos ficam perfeitamente planos.
Você poderia cobrir o banheiro inteiro, e eles nunca se curvariam numa bola.
Para fechar, você precisa de exatamente doze pentágonos.
Não onze.
Não treze. Doze.
Então, o governo corrigiu?
O governo disse não.
E eu adoro isto.
Escreveram que o objetivo de uma placa de trânsito não é conscientizar sobre geometria.""",
'es':"""Hay algo mal en esta señal británica.
Más de 22.000 personas firmaron una petición para corregirla.
¿Puedes verlo?
Mira el balón.
Está hecho solo de hexágonos.
Y un balón hecho solo de hexágonos no puede existir.
No porque sea difícil.
Porque es imposible.
Los hexágonos quedan completamente planos.
Podrías cubrir todo el baño y nunca se curvarían para formar una bola.
Para que cierre necesitas exactamente doce pentágonos.
No once.
No trece. Doce.
Entonces, ¿lo corrigió el gobierno?
El gobierno dijo que no.
Y me encanta.
Escribieron que el propósito de una señal de tráfico no es concienciar sobre geometría.""",
'de':"""Mit diesem britischen Straßenschild stimmt etwas nicht.
Mehr als 22.000 Menschen haben eine Petition unterschrieben, um es zu korrigieren.
Siehst du es?
Schau dir den Ball an.
Er besteht nur aus Sechsecken.
Und einen Ball nur aus Sechsecken kann es nicht geben.
Nicht weil es schwer ist.
Weil es unmöglich ist.
Sechsecke liegen völlig flach.
Du könntest dein ganzes Bad damit fliesen, sie würden sich nie zu einem Ball krümmen.
Damit er sich schließt, brauchst du genau zwölf Fünfecke.
Nicht elf.
Nicht dreizehn. Zwölf.
Hat die Regierung es also korrigiert?
Die Regierung sagte nein.
Und das liebe ich.
Ein Verkehrsschild habe nicht den Zweck, das Bewusstsein für Geometrie zu schärfen.""",
'fr':"""Quelque chose cloche sur ce panneau britannique.
Plus de 22 000 personnes ont signé une pétition pour le corriger.
Tu le vois ?
Regarde le ballon.
Il est fait uniquement d'hexagones.
Et un ballon fait uniquement d'hexagones ne peut pas exister.
Pas parce que c'est dur.
Parce que c'est impossible.
Les hexagones restent parfaitement plats.
Tu pourrais en carreler toute ta salle de bains, ils ne s'enrouleraient jamais en ballon.
Pour qu'il se ferme, il faut exactement douze pentagones.
Pas onze.
Pas treize. Douze.
Alors, le gouvernement l'a corrigé ?
Le gouvernement a dit non.
Et j'adore ça.
Ils ont écrit que le but d'un panneau routier n'est pas de sensibiliser à la géométrie.""",
'id':"""Ada yang salah di rambu jalan Inggris ini.
Lebih dari 22.000 orang menandatangani petisi untuk memperbaikinya.
Kamu bisa melihatnya?
Lihat bolanya.
Hanya terbuat dari segi enam.
Dan bola yang hanya terbuat dari segi enam tidak mungkin ada.
Bukan karena sulit.
Karena mustahil.
Segi enam terbaring rata sempurna.
Kamu bisa melapisi seluruh kamar mandi dengannya, dan tidak akan pernah melengkung jadi bola.
Agar tertutup, kamu butuh tepat dua belas segi lima.
Bukan sebelas.
Bukan tiga belas. Dua belas.
Jadi, apakah pemerintah memperbaikinya?
Pemerintah menolak.
Dan aku suka ini.
Mereka menulis bahwa tujuan rambu lalu lintas bukan meningkatkan kesadaran geometri.""",
'hi':"""इस ब्रिटिश सड़क चिह्न में कुछ ग़लत है।
इसे ठीक करने के लिए 22,000 से ज़्यादा लोगों ने याचिका पर दस्तख़त किए।
क्या आपको दिखा?
गेंद को देखिए।
यह सिर्फ़ षट्भुजों से बनी है।
और सिर्फ़ षट्भुजों वाली गेंद हो ही नहीं सकती।
इसलिए नहीं कि मुश्किल है।
इसलिए कि नामुमकिन है।
षट्भुज बिल्कुल सपाट बैठते हैं।
पूरा बाथरूम उनसे भर दीजिए, वे कभी मुड़कर गेंद नहीं बनेंगे।
बंद होने के लिए ठीक बारह पंचभुज चाहिए।
ग्यारह नहीं।
तेरह नहीं। बारह।
तो क्या सरकार ने इसे ठीक किया?
सरकार ने मना कर दिया।
और मुझे यह बहुत पसंद है।
उन्होंने लिखा: ट्रैफ़िक चिह्न का मक़सद ज्यामिति की जागरूकता बढ़ाना नहीं है।""",
'ar':"""هناك خطأ في لوحة الطريق البريطانية هذه.
وقّع أكثر من 22 ألف شخص عريضة لتصحيحها.
هل تراه؟
انظر إلى الكرة.
إنها مصنوعة من السداسيات فقط.
وكرة من السداسيات فقط لا يمكن أن توجد.
ليس لأنه صعب.
بل لأنه مستحيل.
القطع السداسية تستلقي مسطحة تمامًا.
يمكنك تبليط حمامك كله بها، ولن تنحني أبدًا لتصبح كرة.
لكي تنغلق تحتاج إلى اثنتي عشرة قطعة خماسية بالضبط.
ليس إحدى عشرة.
ولا ثلاث عشرة. اثنتا عشرة.
إذن، هل صححتها الحكومة؟
رفضت الحكومة.
وأنا أحب هذا.
كتبوا أن غرض لوحة المرور ليس نشر الوعي بالهندسة."""}
z=lambda t:f'{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t)%60:02d},{round(t%1*1000):03d}'
if __name__=='__main__':
    O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'srt')
    assert all(a<b for a,b in S) and all(x[1]<=y[0] for x,y in zip(S,S[1:]))
    for d,m in T.items():
        q=m.split('\n'); assert len(q)==len(S),(d,len(q))
        open(f'{O}/levha.{d}.srt','w').write('\n\n'.join(f'{i+1}\n{z(a)} --> {z(b)}\n{x}' for i,((a,b),x) in enumerate(zip(S,q)))+'\n')
        print(d,'en uzun',max(map(len,q)),'harf/sn',round(max(len(x)/(b-a) for (a,b),x in zip(S,q)),1))
