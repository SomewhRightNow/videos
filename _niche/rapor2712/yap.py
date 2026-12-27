import json,statistics as st
# id, konu, kanal, abone(bin), dil, tarih, izlenme, sure, durum, ingilizce notu
R=[
('O2h7Xd5M7Ws','Brezilya ile Afrika arasındaki 950 km’lik yarığın içinde ne var?','Além do Horizonte',22.4,'Portekizce','20.11',6103686,'12:51','bos','Bulduğum tek tam İngilizce sürüm 38 izlenmede.'),
('dTUj7TrdmaY','Amazon’un 5.000 metre altında ne var?','Além do Horizonte',22.4,'Portekizce','18.12',1240609,'14:04','bos','İki İngilizce sürüm var: 118 ve 78 izlenme.'),
('mW1DLzjqbz8','Brezilya neden kıyıdan 1.000 km uzaktaki bir kayada insan tutuyor?','Além do Horizonte',22.4,'Portekizce','07.12',1156495,'13:06','bos','Tam sürüm bulamadım. 6 dakikalık kurum videosu 236, bir Short 1.371 izlenmede.'),
('GIBkiJHPFSc','1968’de patlatılan ada kendi kendine geri büyüdü (Seul, Bamseom)','우리땅탐구소',0.96,'Korece','21.12',943203,'17:51','bos','Tek tam İngilizce sürüm 1 günlük, 16 izlenmede. Short’lar 1.283’te kalmış.'),
('cyUkNR6oK4E','Dakar’da 3 kişi bir KAMAZ kabininde nasıl yaşıyor?','TecnoAtlas',8.7,'İspanyolca','17.12',684025,'19:38','bos','Tek İngilizce sürüm 574 izlenmede. Ama orijinalin kendisinde İngilizce ses var.'),
('KeLvOg5UcBU','Pasifik’te kürekli teknede 159 gün','Pulse of Science',32.1,'İspanyolca','12.12',20351886,'18:59','yari','Onlarca kopya var, en iyi İngilizcesi 39 bin. Orijinalde İngilizce ses var.'),
('TaGWK1f_l-4','71 yaşında, fıçının içinde 127 günde Atlantik','TecnoAtlas',8.7,'İspanyolca','21.12',2451039,'22:01','yari','En iyi İngilizcesi 169 bin. 154 aboneli bir kanal 3 günde 107 bin aldı.'),
('CyRrQXVZ5yw','Aynı ıssız adada iki kazazede grubu: biri öldü, biri yaşadı (1864)','限界奇譚',9.5,'Japonca','18.12',1283263,'28:31','yari','421 aboneli bir kanal 4 günde 164 bin aldı.'),
('uMMwaEpGJxM','2 milyon somonluk yüzen çiftliğin içi','Mastodonte',4.3,'İspanyolca','19.12',1047033,'22:42','yari','En iyi İngilizcesi 194 bin.'),
('JU03hbU6Frw','Everest’e çıkılıyor da K2’ye neden çıkılamıyor?','NoGo Planet TV',4.3,'Japonca','04.12',2179069,'21:48','yari','En iyi yakın İngilizcesi 195 bin.'),
('rzd7QlAQLjw','50.000 yıl önce bir Neandertal’in bir günü','Documentales de Adám',4.2,'İspanyolca','16.12',1734893,'24:38','yari','En iyi İngilizcesi 99 bin.'),
('kYqzEQXxOcI','−50 derecede bombardıman uçağının altındaki cam kürede savaşmak','Motor de la Civilización',44.3,'İspanyolca','14.11',7383899,'19:58','dolu','İngilizcesi 1,9 milyon (Inside the Steel).'),
('X_ZrDb-L3hU','Dolu çelik çubuğu ezince içinde neden delik açılıyor?','Atelier Fig. 1',11.1,'Fransızca','24.12',4414093,'9:42','dolu','Konuyu 815 binlik İngilizce videodan almış, açıklamada kaynağı yazıyor.'),
('S7wA5HB1jPw','Dünyanın en uzun uçuşunda pilotlar nasıl uyuyor?','O Mundo Surpreende',15.9,'Portekizce','08.12',3811282,'21:13','bizde','Bizim 3:34’lük sürümümüz 8 izlenmede.'),
('y2_S8jjHyLA','Antarktika’da dev kar aracının içinde kışlamak','Свет Древних',79.6,'Rusça','17.12',2883461,'23:48','dolu','İngilizcesi 481 bin (Cozy Machines).'),
('aYhxo3x7280','Avustralya’nın batısında neden kimse yaşamıyor?','Kimchi Routes KR',7.7,'Korece','11.12',2363263,'26:19','dolu','İngilizcesi 12,2 milyon (Geography By Geoff).'),
('_ic_Wy4QPss','Lokomotif binlerce km’yi yakıt almadan nasıl gidiyor?','Pulse of Science',32.1,'İspanyolca','18.12',2031497,'23:25','dolu','İngilizcesi 348 bin.'),
('dwyhEbTxlSM','Sibirya’nın derinliği neden keşfedilemiyor?','動く地図で読む世界',7.9,'Japonca','06.12',2012983,'17:22','dolu','İngilizcesi 1,1 milyon (Barren Earth).'),
('nSyL3uFbrfE','Fener bekçileri fırtınada nasıl uyuyordu?','ChronosVerso',24.5,'Portekizce','27.11',1963147,'17:53','dolu','İngilizcesi 1,3 milyon (Runic) ve 1,1 milyon (Life at Sea).'),
('Ide-Ju3WoaU','Dünyanın en büyük yolcu uçağında hayat','O Mundo Surpreende',15.9,'Portekizce','20.12',1958444,'18:52','dolu','İngilizcesi 4,4 milyon (Colossal Feats).'),
('F99nDVA8qjU','Sovyetlerden sonra Venüs’e neden kimse inmedi?','Ojos en el Espacio',4.9,'İspanyolca','02.12',1806178,'14:08','dolu','İngilizcesi 861 bin.'),
('WEHjPkJOnlg','Bilim insanları denize ölü domuz indirdi, ne yedi?','Bestiario Salvaje',5.5,'İspanyolca','07.12',1405798,'15:30','dolu','Timsahlı İngilizcesi 8,2 milyon (BlackWater).'),
('KuOkmckqV8A','Mezarda vücuduna ne oluyor?','Warte Bitte !',1.8,'Almanca','13.12',1387192,'10:21','dolu','İngilizcesi 1,3 milyon.'),
('-6emRBrlfQA','1974’te adaya 9 inek bırakıldı, kimse dönmedi','Curiosamente Graficado',43,'İspanyolca','09.12',1351536,'17:48','dolu','İngilizcesi 3,7 milyon.'),
('oaIXshTDAx8','1000 gol atmak neden imkânsız? (futbol kanalına uygun)','Doksan Dakika Yetmez',52,'Türkçe','10.12',1316057,'10:58','dolu','İngilizcesi 1,8 milyon (Paper Pitch).'),
('z3YNbCjajgs','Sovyet tankçılar neden T-34’ün altında uyuyordu?','Acero por Dentro',1.6,'İspanyolca','02.12',1222507,'9:05','dolu','Yakın İngilizce konu 790 bin. Kanalın tek videosu bu.'),
('S_ylRbanDZw','Deniz rüzgâr türbini teknisyenleri fırtınada nasıl uyuyor?','Махина',3.9,'Rusça','30.11',826116,'41:47','dolu','İngilizcesi 1,6 milyon (Colossal Feats).'),
('2vi5CK3gNJ8','Çernobil’i keşfetmek neden artık imkânsız?','ChronosVerso',24.5,'Portekizce','26.11',2699701,'15:55','tutmadi','8 İngilizce kopya buldum, en iyisi 181 izlenmede.'),
('Xf9s899uLVE','Brezilya’nın denizini boşalttık, altından ne çıktı?','Além do Horizonte',22.4,'Portekizce','12.12',2313034,'13:33','tutmadi','Akdeniz denemelerinin 20’si de 550’nin altında. Hindistan (1,6 milyon) ve Meksika Körfezi (1,2 milyon) ise tuttu.'),
('fGcgWaswMns','İspermeçet balinasıyla neden karşılaşmak istemezsin?','Depth Theory',49.7,'İngilizce','27.10',10814099,'10:00','ing',''),
('SDs41Ke3v4Q','Derin denize timsah bıraktılar, ne yedi?','BlackWater',67,'İngilizce','16.10',8217738,'17:42','ing',''),
('1Y7Qe8HqLqI','En büyük yolcu uçağında 17 saat','Colossal Feats',18.5,'İngilizce','18.11',4365817,'20:23','ing',''),
('16J_eBOjBKA','İnsan nüfusu artmayı hiç bırakmasaydı?','Δ Delta',14.4,'İngilizce','16.12',3979738,'18:12','ing',''),
('_xNGHqvsN6E','Elektrik yokken insanlar kışı nasıl atlatıyordu?','The Shelter Log',13.1,'İngilizce','04.12',2869277,'14:08','ing',''),
('TM4LteCLS_I','Adada 18 yıl yalnız bırakılan kadın','True Survival Stories',14.6,'İngilizce','30.11',2422695,'20:59','ing',''),
('rLHiJxOQwMo','Moğolistan’ın içi neden keşfedilemiyor?','Barren Earth',14.9,'İngilizce','04.12',1771284,'23:11','ing',''),
('OTqSqaQTSNU','Güney Pasifik’ten neden hiçbir şey geçmiyor?','Geo Because',2.3,'İngilizce','07.12',1704480,'14:03','ing',''),
('OQtjQNgJnpE','Hindistan’ın çevresindeki denizi boşalttık','Longitude Lab',5.3,'İngilizce','29.11',1572924,'8:05','ing',''),
('E-RhqN0KhtY','En büyük yolcu uçağında mürettebat nasıl yaşıyor?','All Hands',3.1,'İngilizce','23.12',1233777,'14:34','ing',''),
('6xiEMcAeVzQ','Uçaklar neden 40.000 fitten yükseğe çıkamıyor?','Mach Mechanics',14.1,'İngilizce','26.12',1144251,'16:27','ing',''),
]
s=[int(r[7].split(':')[0])*60+int(r[7].split(':')[1]) for r in R]
print(len(R),'video','medyan sn',st.median(s),'12dk+:',sum(x>=720 for x in s),'farklı kanal',len({r[2] for r in R}))
assert len({r[0] for r in R})==len(R)
json.dump(R,open('veri.json','w'),ensure_ascii=False,indent=0)
H=open('sablon.html').read().replace('/*VERI*/',json.dumps(R,ensure_ascii=False))
open('index.html','w').write(H)
