"""Yufflo kanal açıklaması çevirileri -> kanal_dil.json (channels.update localizations)"""
import json
D={
'en':"""Hi, I'm Yufflo. I have one red backpack and a whole world to see.

Every video is a new adventure: famous cities, hidden places, deep oceans, burning deserts and a few things that shouldn't be possible. You come along and see it all through my eyes.

The places are real. The adventures are animated.

Subscribe and travel with me. Where should we go next?""",
'tr':"""Selam, ben Yufflo. Kırmızı bir sırt çantam ve gezecek koca bir dünyam var.

Her videoda yeni bir macera: ünlü şehirler, gizli kalmış yerler, derin okyanuslar, kavurucu çöller ve mümkün olmaması gereken birkaç şey. Sen de benimle geliyor, hepsini benim gözümden görüyorsun.

Yerler gerçek, maceralar animasyon.

Abone ol, birlikte gezelim. Sırada neresi olsun?""",
'es':"""Hola, soy Yufflo. Tengo una mochila roja y todo un mundo por ver.

Cada video es una nueva aventura: ciudades famosas, lugares escondidos, océanos profundos, desiertos ardientes y algunas cosas que no deberían ser posibles. Ven conmigo y míralo todo a través de mis ojos.

Los lugares son reales. Las aventuras son animadas.

Suscríbete y viaja conmigo. ¿Adónde vamos ahora?""",
'pt':"""Oi, eu sou o Yufflo. Tenho uma mochila vermelha e um mundo inteiro para conhecer.

Cada vídeo é uma nova aventura: cidades famosas, lugares escondidos, oceanos profundos, desertos escaldantes e algumas coisas que não deveriam ser possíveis. Você vem comigo e vê tudo pelos meus olhos.

Os lugares são reais. As aventuras são animadas.

Inscreva-se e viaje comigo. Para onde vamos agora?""",
'de':"""Hi, ich bin Yufflo. Ich habe einen roten Rucksack und eine ganze Welt zu entdecken.

Jedes Video ist ein neues Abenteuer: berühmte Städte, versteckte Orte, tiefe Ozeane, glühende Wüsten und ein paar Dinge, die eigentlich unmöglich sind. Du kommst mit und siehst alles durch meine Augen.

Die Orte sind echt. Die Abenteuer sind animiert.

Abonniere den Kanal und reise mit mir. Wohin geht es als Nächstes?""",
'fr':"""Salut, moi c'est Yufflo. J'ai un sac à dos rouge et le monde entier à découvrir.

Chaque vidéo est une nouvelle aventure : villes célèbres, lieux cachés, océans profonds, déserts brûlants et quelques choses qui ne devraient pas être possibles. Viens avec moi et vois tout à travers mes yeux.

Les lieux sont réels. Les aventures sont animées.

Abonne-toi et voyage avec moi. On va où ensuite ?""",
'hi':"""नमस्ते, मैं हूँ Yufflo। मेरे पास एक लाल बैग है और घूमने के लिए पूरी दुनिया।

हर वीडियो एक नया रोमांच है: मशहूर शहर, छिपी हुई जगहें, गहरे महासागर, तपते रेगिस्तान और कुछ ऐसी चीज़ें जो मुमकिन नहीं होनी चाहिए। आप मेरे साथ चलते हैं और सब कुछ मेरी आँखों से देखते हैं।

जगहें असली हैं। रोमांच एनिमेटेड हैं।

सब्सक्राइब करें और मेरे साथ घूमें। अब हम कहाँ चलें?""",
'id':"""Hai, aku Yufflo. Aku punya satu ransel merah dan seluruh dunia untuk dijelajahi.

Setiap video adalah petualangan baru: kota terkenal, tempat tersembunyi, samudra dalam, gurun yang membara, dan beberapa hal yang seharusnya mustahil. Kamu ikut bersamaku dan melihat semuanya lewat mataku.

Tempatnya nyata. Petualangannya animasi.

Subscribe dan ikut berpetualang bersamaku. Ke mana kita selanjutnya?""",
'ja':"""やあ、ぼくはYufflo。赤いリュックひとつで、世界中を旅しているよ。

動画は毎回が新しい冒険。有名な街、かくれた場所、深い海、灼熱の砂漠、そして「ありえない」はずのものまで。きみも一緒に来て、ぼくの目線で全部見てね。

場所は本物。冒険はアニメーション。

チャンネル登録して、一緒に旅しよう。次はどこへ行く？""",
'ar':"""مرحبًا، أنا Yufflo. لدي حقيبة ظهر حمراء وعالم كامل لأكتشفه.

كل فيديو مغامرة جديدة: مدن شهيرة وأماكن خفية ومحيطات عميقة وصحارٍ حارقة وبعض الأشياء التي لا يُفترض أن تكون ممكنة. رافقني وشاهد كل شيء من خلال عينيّ.

الأماكن حقيقية، والمغامرات رسوم متحركة.

اشترك وسافر معي. إلى أين نذهب بعد ذلك؟"""}
assert all(len(v)<=1000 for v in D.values()); json.dump({k:{'title':'Yufflo','description':v} for k,v in D.items()},open('kanal_dil.json','w'),ensure_ascii=False); print({k:len(v) for k,v in D.items()})
