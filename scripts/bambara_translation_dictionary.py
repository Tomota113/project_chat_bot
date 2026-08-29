import re
import csv
from pathlib import Path

# DonnÃ©es brutes (exemple)
raw_data = """
bambara,francais
daÌ,daÌâ†’ÌŒâ†’ 2228
da,daÌâ†’ÌŒâ†’ 2228
daÌ€,daÌ€â†’ÌŒâ†’ 12
daÌ€a,daÌ€aâ†’ÌŒâ†’ 51Voir entrÃ©e principale :daÌ€ga.
daa,daÌ€aâ†’ÌŒâ†’ 51Voir entrÃ©e principale :daÌ€ga.
daÌaba,daÌabaâ†’ÌŒdaÌba.
daaba,daÌabaâ†’ÌŒdaÌba.
daabo,Daaboâ†’ÌŒDabo.
daÌ€adala,daÌ€adala( canari crÃ©er *agent permanent )
daadala,daÌ€adala( canari crÃ©er *agent permanent )
daÌ€aduru,daÌ€aduru( canari )
daaduru,daÌ€aduru( canari )
daÌ€amÉ›,daÌ€amÉ›â†’ÌŒ
daamÉ›,daÌ€amÉ›â†’ÌŒ
daamÃ¨,daÌ€amÉ›â†’ÌŒ
daÌ€amu,daÌ€amuâ†’ÌŒâ†’ 81Source :(ar. da:ma 'durer').
daamu,daÌ€amuâ†’ÌŒâ†’ 81Source :(ar. da:ma 'durer').
daÌ€an,daÌ€anâ†’ÌŒâ†’ 2daÌ€nga.
daan,daÌ€anâ†’ÌŒâ†’ 2daÌ€nga.
daÌ€ana,daÌ€anaâ†’ÌŒdaÌ€anÉ›.daÌ€na.
daana,daÌ€anaâ†’ÌŒdaÌ€anÉ›.daÌ€na.
daÌ€anajugu,daÌ€anajugu( comportement mÃ©chant )daÌ€anÉ›jugu.daÌ€najugu.
daanajugu,daÌ€anajugu( comportement mÃ©chant )daÌ€anÉ›jugu.daÌ€najugu.
daÌ€anÉ›,daÌ€anÉ›â†’ÌŒdaÌ€ana;daÌ€na.
daanÉ›,daÌ€anÉ›â†’ÌŒdaÌ€ana;daÌ€na.
daanÃ¨,daÌ€anÉ›â†’ÌŒdaÌ€ana;daÌ€na.
daÌ€anÉ›jugu,daÌ€anÉ›jugu( comportement mÃ©chant )daÌ€anajugu;daÌ€najugu.
daanÉ›jugu,daÌ€anÉ›jugu( comportement mÃ©chant )daÌ€anajugu;daÌ€najugu.
daanÃ¨jugu,daÌ€anÉ›jugu( comportement mÃ©chant )daÌ€anajugu;daÌ€najugu.
daÌ€ani,daÌ€aniâ†’ÌŒvt.
daani,daÌ€aniâ†’ÌŒvt.
daÌ€anin,daÌ€anin( canari *diminutif )
daanin,daÌ€anin( canari *diminutif )
daÌ€ankun,daÌ€ankunâ†’ÌŒâ†’ 4daÌ€nkun.daÌ€ankun.
daankun,daÌ€ankunâ†’ÌŒâ†’ 4daÌ€nkun.daÌ€ankun.
daÌ€ansÉ”gÉ”,daÌ€ansÉ”gÉ”( salutation )
daansÉ”gÉ”,daÌ€ansÉ”gÉ”( salutation )
daansÃ²gÃ²,daÌ€ansÉ”gÉ”( salutation )
daaru salaami,Daaru Salaamiâ†’ÌŒDarisalamu.Darasalamu.
daÌba,daÌbaâ†’ÌŒVoir entrÃ©e principale :daÌaba.
daba,daÌbaâ†’ÌŒVoir entrÃ©e principale :daÌaba.
daÌ€ba,daÌ€baâ†’ÌŒâ†’ 44
daÌbaa,daÌbaa( crÃ©er *agent occasionnel )daÌbaga;daÌnbaga;daÌnbaa.
dabaa,daÌbaa( crÃ©er *agent occasionnel )daÌbaga;daÌnbaga;daÌnbaa.
daÌbaatÉ”,daÌbaatÉ”( poser *agent occasionnel *statif )Voir entrÃ©e principale :daÌbagatÉ”.
dabaatÉ”,daÌbaatÉ”( poser *agent occasionnel *statif )Voir entrÃ©e principale :daÌbagatÉ”.
dabaatÃ²,daÌbaatÉ”( poser *agent occasionnel *statif )Voir entrÃ©e principale :daÌbagatÉ”.
daÌbabara,daÌbabara( encre calebasse )
dababara,daÌbabara( encre calebasse )
daÌ€bacÉ›,daÌ€bacÉ›( houe mÃ¢le )daÌ€bacÉ›man.
dabacÉ›,daÌ€bacÉ›( houe mÃ¢le )daÌ€bacÉ›man.
dabacÃ¨,daÌ€bacÉ›( houe mÃ¢le )daÌ€bacÉ›man.
daÌ€bacÉ›man,daÌ€bacÉ›man( houe mÃ¢le *adjectivateur )Voir entrÃ©e principale :daÌ€bacÉ›.
dabacÉ›man,daÌ€bacÉ›man( houe mÃ¢le *adjectivateur )Voir entrÃ©e principale :daÌ€bacÉ›.
dabacÃ¨man,daÌ€bacÉ›man( houe mÃ¢le *adjectivateur )Voir entrÃ©e principale :daÌ€bacÉ›.
daÌ€bada,daÌ€bada( houe bouche )
dabada,daÌ€bada( houe bouche )
daÌ€badaba,daÌ€badaba( *augmentatif )
dabadaba,daÌ€badaba( *augmentatif )
daÌ€badababilen,daÌ€badababilen( houe bouche *augmentatif rouge )daÌ€badabilen.daÌ€badababilennin;daÌ€badablen.
dabadababilen,daÌ€badababilen( houe bouche *augmentatif rouge )daÌ€badabilen.daÌ€badababilennin;daÌ€badablen.
daÌ€badababilennin,daÌ€badababilennin( houe bouche *augmentatif rouge *diminutif )daÌ€badabilen.daÌ€badababilen;daÌ€badablen.
dabadababilennin,daÌ€badababilennin( houe bouche *augmentatif rouge *diminutif )daÌ€badabilen.daÌ€badababilen;daÌ€badablen.
daÌ€badabilen,daÌ€badabilen( houe bouche rouge )daÌ€badababilen;daÌ€badababilennin;daÌ€badablen.
dabadabilen,daÌ€badabilen( houe bouche rouge )daÌ€badababilen;daÌ€badababilennin;daÌ€badablen.
daÌ€badablen,daÌ€badablen( houe bouche rouge )daÌ€badabilen.daÌ€badababilen;daÌ€badababilennin;daÌ€badablen.
dabadablen,daÌ€badablen( houe bouche rouge )daÌ€badabilen.daÌ€badababilen;daÌ€badababilennin;daÌ€badablen.
daÌ€badaninbilen,daÌ€badaninbilen( *diminutif rouge )daÌ€badaninblen.
dabadaninbilen,daÌ€badaninbilen( *diminutif rouge )daÌ€badaninblen.
daÌ€badaninblen,daÌ€badaninblen( *diminutif rouge )daÌ€badaninbilen.daÌ€badaninblen.
dabadaninblen,daÌ€badaninblen( *diminutif rouge )daÌ€badaninbilen.daÌ€badaninblen.
daÌ€badugukolo,daÌ€badugukolo( houe terre [ terre os ] )
dabadugukolo,daÌ€badugukolo( houe terre [ terre os ] )
daÌbaga,daÌbaga( crÃ©er *agent occasionnel )daÌbaa.daÌnbaga;daÌnbaa.
dabaga,daÌbaga( crÃ©er *agent occasionnel )daÌbaa.daÌnbaga;daÌnbaa.
daÌbagatÉ”,daÌbagatÉ”( poser *agent occasionnel *statif )daÌbaatÉ”.
dabagatÉ”,daÌbagatÉ”( poser *agent occasionnel *statif )daÌbaatÉ”.
dabagatÃ²,daÌbagatÉ”( poser *agent occasionnel *statif )daÌbaatÉ”.
daÌbaji,daÌbaji( encre eau )
dabaji,daÌbaji( encre eau )
daÌ€bajula,daÌ€bajula( houe commerÃ§ant )daÌ€bajura.
dabajula,daÌ€bajula( houe commerÃ§ant )daÌ€bajura.
daÌ€bajura,daÌ€bajura( houe commerÃ§ant )Voir entrÃ©e principale :daÌ€bajula.
dabajura,daÌ€bajura( houe commerÃ§ant )Voir entrÃ©e principale :daÌ€bajula.
daÌ€ba-kaÌ€la,daÌ€ba-kaÌ€la( houe tige )
daba-kala,daÌ€ba-kaÌ€la( houe tige )
daÌ€bakalankÉ”yÉ”,daÌ€bakalankÉ”yÉ”( houe tige aubergine.africaine )
dabakalankÉ”yÉ”,daÌ€bakalankÉ”yÉ”( houe tige aubergine.africaine )
dabakalankÃ²yÃ²,daÌ€bakalankÉ”yÉ”( houe tige aubergine.africaine )
daÌ€bakalasunsun,daÌ€bakalasunsun( houe tige kaki.de.brousse )
dabakalasunsun,daÌ€bakalasunsun( houe tige kaki.de.brousse )
daÌ€bakamalen,daÌ€bakamalen( houe jeune.homme )
dabakamalen,daÌ€bakamalen( houe jeune.homme )
daÌ€bakisÉ›,daÌ€bakisÉ›( houe grain )
dabakisÉ›,daÌ€bakisÉ›( houe grain )
dabakisÃ¨,daÌ€bakisÉ›( houe grain )
daÌ€bali,daÌ€baliâ†’ÌŒâ†’ 284daÌ€bari;dÉ›Ì€bÉ›li.
dabali,daÌ€baliâ†’ÌŒâ†’ 284daÌ€bari;dÉ›Ì€bÉ›li.
daÌ€baliban,daÌ€baliban( moyen terminer )
dabaliban,daÌ€baliban( moyen terminer )
daÌ€balibana,daÌ€balibana( moyen maladie )
dabalibana,daÌ€balibana( moyen maladie )
daÌ€balibanko,daÌ€balibanko( moyen terminer affaire )
dabalibanko,daÌ€balibanko( moyen terminer affaire )
daÌ€balijuguya,daÌ€balijuguya( moyen mÃ©chant *abstractif )
dabalijuguya,daÌ€balijuguya( moyen mÃ©chant *abstractif )
daÌ€bamasa,daÌ€bamasa( houe roi )
dabamasa,daÌ€bamasa( houe roi )
daÌ€bamisi,daÌ€bamisi( houe bovidÃ© )
dabamisi,daÌ€bamisi( houe bovidÃ© )
daÌ€bamuso,daÌ€bamuso( houe fÃ©minin )daÌ€bamusoman.
dabamuso,daÌ€bamuso( houe fÃ©minin )daÌ€bamusoman.
daÌ€bamusoman,daÌ€bamusoman( houe femme *adjectivateur )Voir entrÃ©e principale :daÌ€bamuso.
dabamusoman,daÌ€bamusoman( houe femme *adjectivateur )Voir entrÃ©e principale :daÌ€bamuso.
daban,Dabanâ†’ÌŒ
dabanaani,Dabanaaniâ†’ÌŒ
daÌ€baÅ‹ana,daÌ€baÅ‹ana( houe champion )
dabaÅ‹ana,daÌ€baÅ‹ana( houe champion )
daÌ€baninkurun,daÌ€baninkurun( houe *diminutif court )
dabaninkurun,daÌ€baninkurun( houe *diminutif court )
daÌbara,daÌbara( bouche calebasse )
dabara,daÌbara( bouche calebasse )
daÌbarajÉ›,daÌbarajÉ›( bouche [ bouche calebasse ] blanc )
dabarajÉ›,daÌbarajÉ›( bouche [ bouche calebasse ] blanc )
dabarajÃ¨,daÌbarajÉ›( bouche [ bouche calebasse ] blanc )
daÌ€bari,daÌ€bariâ†’ÌŒdaÌ€bali.daÌ€bari;dÉ›Ì€bÉ›li.
dabari,daÌ€bariâ†’ÌŒdaÌ€bali.daÌ€bari;dÉ›Ì€bÉ›li.
daÌbÉ›Ì€n,daÌbÉ›Ì€n( bouche se.rencontrer )vt.Voir entrÃ©e principale :daÌlabÉ›Ì€n.
dabÉ›n,daÌbÉ›Ì€n( bouche se.rencontrer )vt.Voir entrÃ©e principale :daÌlabÉ›Ì€n.
dabÃ¨n,daÌbÉ›Ì€n( bouche se.rencontrer )vt.Voir entrÃ©e principale :daÌlabÉ›Ì€n.
daÌbÉ›rÉ›bÉ›rÉ›ma,daÌbÉ›rÉ›bÉ›rÉ›maâ†’ÌŒvt.
dabÉ›rÉ›bÉ›rÉ›ma,daÌbÉ›rÉ›bÉ›rÉ›maâ†’ÌŒvt.
dabÃ¨rÃ¨bÃ¨rÃ¨ma,daÌbÉ›rÉ›bÉ›rÉ›maâ†’ÌŒvt.
dabi,Dabiâ†’ÌŒ
daÌbi,daÌbiâ†’ÌŒâ†’ 2
dabi,daÌbiâ†’ÌŒâ†’ 2
daÌ€bi,daÌ€biâ†’ÌŒâ†’ 22
daÌbiÌ€la,daÌbiÌ€la( bouche mettre )vt.
dabila,daÌbiÌ€la( bouche mettre )vt.
daÌbilabali,daÌbilabali( cesser [ bouche mettre ] PTCP.NEG )
dabilabali,daÌbilabali( cesser [ bouche mettre ] PTCP.NEG )
daÌ€bilen,daÌ€bilen( chanvre rouge )daÌ€bilennin.
dabilen,daÌ€bilen( chanvre rouge )daÌ€bilennin.
daÌ€bilennin,daÌ€bilennin( chanvre rouge *diminutif )Voir entrÃ©e principale :daÌ€bilen.
dabilennin,daÌ€bilennin( chanvre rouge *diminutif )Voir entrÃ©e principale :daÌ€bilen.
daÌ€biÉ²ama,daÌ€biÉ²ama( engoulevent force.occulte )
dabiÉ²ama,daÌ€biÉ²ama( engoulevent force.occulte )
dabinyama,daÌ€biÉ²ama( engoulevent force.occulte )
daÌbiri,daÌbiri( bouche courber )vt.daÌbri.
dabiri,daÌbiri( bouche courber )vt.daÌbri.
daÌbirilan,daÌbirilan( renverser [ bouche courber ] *instrumental )
dabirilan,daÌbirilan( renverser [ bouche courber ] *instrumental )
dabo,Daboâ†’ÌŒVoir entrÃ©e principale :Daabo.
daÌbÉ”,daÌbÉ”( bouche sortie )
dabÉ”,daÌbÉ”( bouche sortie )
dabÃ²,daÌbÉ”( bouche sortie )
daÌbÉ”boÌ€nbonkÉ”ÌrÉ”,daÌbÉ”boÌ€nbonkÉ”ÌrÉ”( bouche sortir menton sous )
dabÉ”bonbonkÉ”rÉ”,daÌbÉ”boÌ€nbonkÉ”ÌrÉ”( bouche sortir menton sous )
dabÃ²bonbonkÃ²rÃ²,daÌbÉ”boÌ€nbonkÉ”ÌrÉ”( bouche sortir menton sous )
daÌbÉ”lan,daÌbÉ”lan( commencer [ bouche sortir ] *instrumental )
dabÉ”lan,daÌbÉ”lan( commencer [ bouche sortir ] *instrumental )
dabÃ²lan,daÌbÉ”lan( commencer [ bouche sortir ] *instrumental )
daÌbÉ”li,daÌbÉ”li( commencer [ bouche sortir ] *nom d'action )
dabÉ”li,daÌbÉ”li( commencer [ bouche sortir ] *nom d'action )
dabÃ²li,daÌbÉ”li( commencer [ bouche sortir ] *nom d'action )
daÌbolo,daÌbolo( crÃ©er bras )
dabolo,daÌbolo( crÃ©er bras )
daÌbÉ”lÉ”,daÌbÉ”lÉ”( bouche piquet )daÌbÉ”Ì€lÉ”.
dabÉ”lÉ”,daÌbÉ”lÉ”( bouche piquet )daÌbÉ”Ì€lÉ”.
dabÃ²lÃ²,daÌbÉ”lÉ”( bouche piquet )daÌbÉ”Ì€lÉ”.
daÌbÉ”lÉ”wÉ”lÉ”sÉ”,daÌbÉ”lÉ”wÉ”lÉ”sÉ”( bec [ bouche piquet ] faucille )
dabÉ”lÉ”wÉ”lÉ”sÉ”,daÌbÉ”lÉ”wÉ”lÉ”sÉ”( bec [ bouche piquet ] faucille )
dabÃ²lÃ²wÃ²lÃ²sÃ²,daÌbÉ”lÉ”wÉ”lÉ”sÉ”( bec [ bouche piquet ] faucille )
daÌbÉ”lÉ”wÉ”lÉ”sÉ”jÉ›man,daÌbÉ”lÉ”wÉ”lÉ”sÉ”jÉ›man( ibis.sacrÃ© [ bec [ bouche piquet ] faucille ] blanc [ blanc *adjectivateur ] )
dabÉ”lÉ”wÉ”lÉ”sÉ”jÉ›man,daÌbÉ”lÉ”wÉ”lÉ”sÉ”jÉ›man( ibis.sacrÃ© [ bec [ bouche piquet ] faucille ] blanc [ blanc *adjectivateur ] )
dabÃ²lÃ²wÃ²lÃ²sÃ²jÃ¨man,daÌbÉ”lÉ”wÉ”lÉ”sÉ”jÉ›man( ibis.sacrÃ© [ bec [ bouche piquet ] faucille ] blanc [ blanc *adjectivateur ] )
daÌbÉ”nkama,daÌbÉ”nkama( commencer [ bouche sortir ] *je pour [ cou *Ã  ] )
dabÉ”nkama,daÌbÉ”nkama( commencer [ bouche sortir ] *je pour [ cou *Ã  ] )
dabÃ²nkama,daÌbÉ”nkama( commencer [ bouche sortir ] *je pour [ cou *Ã  ] )
daÌbri,daÌbri( bouche courber )vt.daÌbiri.daÌbri.
dabri,daÌbri( bouche courber )vt.daÌbiri.daÌbri.
daÌbulu,daÌbulu( bouche tuyau )daÌburu.daÌbulu.
dabulu,daÌbulu( bouche tuyau )daÌburu.daÌbulu.
daÌ€bulu,daÌ€bulu( chanvre feuille )
daÌburu,daÌburu( bouche tuyau )daÌbulu.
daburu,daÌburu( bouche tuyau )daÌbulu.
daÌcÉ›Ì€,daÌcÉ›Ì€( bouche ramasser )vr.
dacÉ›,daÌcÉ›Ì€( bouche ramasser )vr.
dacÃ¨,daÌcÉ›Ì€( bouche ramasser )vr.
daÌcÉ›Ì€n,daÌcÉ›Ì€n( bouche moudre )vt.
dacÉ›n,daÌcÉ›Ì€n( bouche moudre )vt.
dacÃ¨n,daÌcÉ›Ì€n( bouche moudre )vt.
daÌci,daÌci( bouche trait )
daci,daÌci( bouche trait )
daÌcogo,daÌcogo( crÃ©er maniÃ¨re )
dacogo,daÌcogo( crÃ©er maniÃ¨re )
daÌdaÌ€,DaÌdaÌ€â†’ÌŒDaÌuda.DaÌwuda.
dada,DaÌdaÌ€â†’ÌŒDaÌuda.DaÌwuda.
daÌde,daÌde( bouche se.taire )daÌje;daÌden.
dade,daÌde( bouche se.taire )daÌje;daÌden.
daÌdeÌ€,daÌdeÌ€( bouche se.taire )vr.daÌjeÌ€;daÌdeÌ€n.
daÌden,daÌden( bouche se.taire )daÌde.daÌje;daÌden.
daden,daÌden( bouche se.taire )daÌde.daÌje;daÌden.
daÌdeÌ€n,daÌdeÌ€n( bouche se.taire )vr.daÌdeÌ€.daÌjeÌ€;daÌdeÌ€n.
daÌdigi,daÌdigi( bouche presser )
dadigi,daÌdigi( bouche presser )
daÌdimi,daÌdimi( bouche souffrance )
dadimi,daÌdimi( bouche souffrance )
daÌdiya,daÌdiya( bouche bon.goÃ»t [ agrÃ©able *en verbe dynamique ] )
dadiya,daÌdiya( bouche bon.goÃ»t [ agrÃ©able *en verbe dynamique ] )
daÌdiyalan,daÌdiyalan( aiguiser [ bouche rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] ] *instrumental )
dadiyalan,daÌdiyalan( aiguiser [ bouche rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] ] *instrumental )
daÌdo,daÌdoâ†’ÌŒvt.
dado,daÌdoâ†’ÌŒvt.
daÌdoÌ€n,daÌdoÌ€n( bouche entrer )
dadon,daÌdoÌ€n( bouche entrer )
daÌdÉ”n,daÌdÉ”n( bouche connaÃ®tre )
dadÉ”n,daÌdÉ”n( bouche connaÃ®tre )
dadÃ²n,daÌdÉ”n( bouche connaÃ®tre )
daÌdÉ”nbali,daÌdÉ”nbali( connaÃ®tre [ bouche connaÃ®tre ] PTCP.NEG )
dadÉ”nbali,daÌdÉ”nbali( connaÃ®tre [ bouche connaÃ®tre ] PTCP.NEG )
dadÃ²nbali,daÌdÉ”nbali( connaÃ®tre [ bouche connaÃ®tre ] PTCP.NEG )
daÌdonkan,daÌdonkan( bouche entrer cou )
dadonkan,daÌdonkan( bouche entrer cou )
daÌduÌ€gula,daÌduÌ€gula( bouche terre *nom de lieu )
dadugula,daÌduÌ€gula( bouche terre *nom de lieu )
daÌduman,daÌduman( bouche agrÃ©able [ agrÃ©able *adjectivateur ] )
daduman,daÌduman( bouche agrÃ©able [ agrÃ©able *adjectivateur ] )
daÌfa,daÌfa( bouche remplir )vt.
dafa,daÌfa( bouche remplir )vt.
daÌfabali,daÌfabali( complÃ©ter [ bouche remplir ] PTCP.NEG )
dafabali,daÌfabali( complÃ©ter [ bouche remplir ] PTCP.NEG )
daÌfaji,daÌfaji( bouche remplir eau )
dafaji,daÌfaji( bouche remplir eau )
daÌfalan,daÌfalan( complÃ©ter [ bouche remplir ] *instrumental )
dafalan,daÌfalan( complÃ©ter [ bouche remplir ] *instrumental )
daÌfalen,daÌfalen( complÃ©ter [ bouche remplir ] *participe rÃ©sultatif )
dafalen,daÌfalen( complÃ©ter [ bouche remplir ] *participe rÃ©sultatif )
daÌfaÌ€len,daÌfaÌ€len( bouche Ã©changer )vr.
daÌfalenya,daÌfalenya( complÃ©ter [ bouche remplir ] *participe rÃ©sultatif *abstractif )
dafalenya,daÌfalenya( complÃ©ter [ bouche remplir ] *participe rÃ©sultatif *abstractif )
daÌfanÉ›,daÌfanÉ›( bouche remplir langue )daÌfanÉ›n.daÌfanÉ›.
dafanÉ›,daÌfanÉ›( bouche remplir langue )daÌfanÉ›n.daÌfanÉ›.
dafanÃ¨,daÌfanÉ›( bouche remplir langue )daÌfanÉ›n.daÌfanÉ›.
daÌfanÉ›n,daÌfanÉ›n( bouche remplir langue )daÌfanÉ›.
dafanÉ›n,daÌfanÉ›n( bouche remplir langue )daÌfanÉ›.
dafanÃ¨n,daÌfanÉ›n( bouche remplir langue )daÌfanÉ›.
daÌfara,daÌfara( bouche diviser )
dafara,daÌfara( bouche diviser )
daÌfarakasi,daÌfarakasi( bouche diviser pleurer )vi.
dafarakasi,daÌfarakasi( bouche diviser pleurer )vi.
daÌfasankÉ”rÉ”,daÌfasankÉ”rÉ”( bouche rÃ©sistant vieux )
dafasankÉ”rÉ”,daÌfasankÉ”rÉ”( bouche rÃ©sistant vieux )
dafasankÃ²rÃ²,daÌfasankÉ”rÉ”( bouche rÃ©sistant vieux )
daÌfata,daÌfata( complÃ©ter [ bouche remplir ] *participe potentiel )
dafata,daÌfata( complÃ©ter [ bouche remplir ] *participe potentiel )
dafe,Dafeâ†’ÌŒDaw.Ndaw.
daÌfe,DaÌfeâ†’ÌŒVoir :Daw.
dafe,DaÌfeâ†’ÌŒVoir :Daw.
daÌfÉ›Ì€,daÌfÉ›Ì€( bouche par )
dafÉ›,daÌfÉ›Ì€( bouche par )
dafÃ¨,daÌfÉ›Ì€( bouche par )
daÌ€fe,daÌ€feâ†’ÌŒâ†’ 3
dafe,daÌ€feâ†’ÌŒâ†’ 3
daÌfÉ›dugu,daÌfÉ›dugu( auprÃ¨s [ bouche par ] terre )
dafÉ›dugu,daÌfÉ›dugu( auprÃ¨s [ bouche par ] terre )
dafÃ¨dugu,daÌfÉ›dugu( auprÃ¨s [ bouche par ] terre )
daÌfÉ›la,daÌfÉ›la( auprÃ¨s [ bouche par ] *nom de lieu )
dafÉ›la,daÌfÉ›la( auprÃ¨s [ bouche par ] *nom de lieu )
dafÃ¨la,daÌfÉ›la( auprÃ¨s [ bouche par ] *nom de lieu )
daÌfele,daÌfele( bouche germer )daÌfalen.daÌfÉ›lÉ›n.
dafele,daÌfele( bouche germer )daÌfalen.daÌfÉ›lÉ›n.
daÌfÉ›lÉ›n,daÌfÉ›lÉ›n( bouche germer )daÌfalen.daÌfele.
dafÉ›lÉ›n,daÌfÉ›lÉ›n( bouche germer )daÌfalen.daÌfele.
dafÃ¨lÃ¨n,daÌfÉ›lÉ›n( bouche germer )daÌfalen.daÌfele.
daÌfÉ›n,daÌfÉ›n( crÃ©er chose )daÌnfÉ›n.
dafÉ›n,daÌfÉ›n( crÃ©er chose )daÌnfÉ›n.
dafÃ¨n,daÌfÉ›n( crÃ©er chose )daÌnfÉ›n.
daÌfila,daÌfila( jour deux )daÌfla.
dafila,daÌfila( jour deux )daÌfla.
daÌfiÌ€la,daÌfiÌ€la( bouche deux )daÌflaÌ€.
daÌfili,daÌfili( bouche erreur )daÌfli.
dafili,daÌfili( bouche erreur )daÌfli.
daÌfilici,daÌfilici( bouche jeter commission )daÌflici.
dafilici,daÌfilici( bouche jeter commission )daÌflici.
daÌfilifiÌ€li,daÌfilifiÌ€li( bouche jeter jeter )vt.daÌflifli.
dafilifili,daÌfilifiÌ€li( bouche jeter jeter )vt.daÌflifli.
daÌfin,daÌfin( bouche noir )
dafin,daÌfin( bouche noir )
daÌfiÉ²É›,daÌfiÉ²É›( bouche vent )daÌfiyÉ›n.
dafiÉ²É›,daÌfiÉ²É›( bouche vent )daÌfiyÉ›n.
dafinyÃ¨,daÌfiÉ²É›( bouche vent )daÌfiyÉ›n.
daÌfiri,daÌfiri( bouche renverser )vt.daÌfri.
dafiri,daÌfiri( bouche renverser )vt.daÌfri.
daÌfiyÉ›,daÌfiyÉ›( bouche souffler )vt.daÌfyÉ›.
dafiyÉ›,daÌfiyÉ›( bouche souffler )vt.daÌfyÉ›.
dafiyÃ¨,daÌfiyÉ›( bouche souffler )vt.daÌfyÉ›.
daÌfiyÉ›n,daÌfiyÉ›n( bouche vent )daÌfiÉ²É›.daÌfiyÉ›n.
dafiyÉ›n,daÌfiyÉ›n( bouche vent )daÌfiÉ²É›.daÌfiyÉ›n.
dafiyÃ¨n,daÌfiyÉ›n( bouche vent )daÌfiÉ²É›.daÌfiyÉ›n.
daÌfla,daÌfla( jour deux )daÌfila.daÌfla.
dafla,daÌfla( jour deux )daÌfila.daÌfla.
daÌflaÌ€,daÌflaÌ€( bouche deux )daÌfiÌ€la.daÌflaÌ€.
daÌfli,daÌfli( bouche erreur )daÌfili.daÌfli.
dafli,daÌfli( bouche erreur )daÌfili.daÌfli.
daÌflici,daÌflici( bouche jeter commission )daÌfilici.daÌflici.
daflici,daÌflici( bouche jeter commission )daÌfilici.daÌflici.
daÌflifli,daÌflifli( bouche jeter jeter )vt.daÌfilifiÌ€li.daÌflifli.
daflifli,daÌflifli( bouche jeter jeter )vt.daÌfilifiÌ€li.daÌflifli.
daÌfÉ”,daÌfÉ”( bouche rater )vt.
dafÉ”,daÌfÉ”( bouche rater )vt.
dafÃ²,daÌfÉ”( bouche rater )vt.
daÌfoni,daÌfoni( bouche dÃ©tacher )
dafoni,daÌfoni( bouche dÃ©tacher )
daÌforon,daÌforon( bouche aspirer )
daforon,daÌforon( bouche aspirer )
daÌfoÌ€ron,daÌfoÌ€ron( bouche aspirer )vr.
daÌfri,daÌfri( bouche renverser )vt.daÌfiri.daÌfri.
dafri,daÌfri( bouche renverser )vt.daÌfiri.daÌfri.
daÌ€fu,daÌ€fu( chanvre fibre )
dafu,daÌ€fu( chanvre fibre )
daÌfurugu,daÌfurugu( bouche bon.ou.mauvais.cÃ´tÃ© )daÌfuruku.daÌfurugu.
dafurugu,daÌfurugu( bouche bon.ou.mauvais.cÃ´tÃ© )daÌfuruku.daÌfurugu.
daÌfuruku,daÌfuruku( bouche bon.ou.mauvais.cÃ´tÃ© )daÌfurugu.
dafuruku,daÌfuruku( bouche bon.ou.mauvais.cÃ´tÃ© )daÌfurugu.
daÌfyÉ›,daÌfyÉ›( bouche souffler )vt.Voir entrÃ©e principale :daÌfiyÉ›.
dafyÉ›,daÌfyÉ›( bouche souffler )vt.Voir entrÃ©e principale :daÌfiyÉ›.
dafyÃ¨,daÌfyÉ›( bouche souffler )vt.Voir entrÃ©e principale :daÌfiyÉ›.
daÌga,daÌgaâ†’ÌŒâ†’ 57
daga,daÌgaâ†’ÌŒâ†’ 57
daÌ€ga,daÌ€gaâ†’ÌŒâ†’ 199daÌ€a.
daÌgabÉ”ndala,daÌgabÉ”ndala( assiÃ©ger sortir *je auprÃ¨s [ bouche Ã  ] )
dagabÉ”ndala,daÌgabÉ”ndala( assiÃ©ger sortir *je auprÃ¨s [ bouche Ã  ] )
dagabÃ²ndala,daÌgabÉ”ndala( assiÃ©ger sortir *je auprÃ¨s [ bouche Ã  ] )
daÌ€gadilala,daÌ€gadilala( canari fabriquer *agent permanent )daÌ€gadlala.
dagadilala,daÌ€gadilala( canari fabriquer *agent permanent )daÌ€gadlala.
daÌ€gadlala,daÌ€gadlala( canari fabriquer *agent permanent )daÌ€gadilala.daÌ€gadlala.
dagadlala,daÌ€gadlala( canari fabriquer *agent permanent )daÌ€gadilala.daÌ€gadlala.
daÌ€gadon,daÌ€gadon( canari entrer )
dagadon,daÌ€gadon( canari entrer )
daÌ€gadonna,daÌ€gadonna( canari entrer *agent permanent )
dagadonna,daÌ€gadonna( canari entrer *agent permanent )
daÌgala,daÌgalaâ†’ÌŒvt.
dagala,daÌgalaâ†’ÌŒvt.
daÌgalaka,daÌgalaka( bouche )daÌgÉ›lÉ›kÉ›.daÌgwÉ›lÉ›kÉ›;daÌgalaka.
dagalaka,daÌgalaka( bouche )daÌgÉ›lÉ›kÉ›.daÌgwÉ›lÉ›kÉ›;daÌgalaka.
daÌgan,daÌganâ†’ÌŒdaÌnga.daÌgan.
dagan,daÌganâ†’ÌŒdaÌnga.daÌgan.
daÌ€gan,daÌ€ganâ†’ÌŒdaÌ€nga.
daÌ€ganba,daÌ€ganba( arbre.Afzelia.africana *augmentatif )daÌ€ngaba.
daganba,daÌ€ganba( arbre.Afzelia.africana *augmentatif )daÌ€ngaba.
daÌgannan,daÌgannan( bouche chauffer *instrumental )daÌgwannan.
dagannan,daÌgannan( bouche chauffer *instrumental )daÌgwannan.
daÌ€gannin,daÌ€gannin( arbre.Afzelia.africana *diminutif )daÌ€nganin.
dagannin,daÌ€gannin( arbre.Afzelia.africana *diminutif )daÌ€nganin.
daÌgaran,daÌgaran( bouche entraver )daÌgwaran.
dagaran,daÌgaran( bouche entraver )daÌgwaran.
daÌ€gasigidagala,daÌ€gasigidagala( canari asseoir canari Ã  )Voir entrÃ©e principale :daÌ€ga-siÌ€gi-daÌ€ga-laÌ.
dagasigidagala,daÌ€gasigidagala( canari asseoir canari Ã  )Voir entrÃ©e principale :daÌ€ga-siÌ€gi-daÌ€ga-laÌ.
daÌ€ga-siÌ€gi-daÌ€ga-laÌ,daÌ€ga-siÌ€gi-daÌ€ga-laÌ( canari asseoir canari Ã  )daÌ€gasigidagala.
daga-sigi-daga-la,daÌ€ga-siÌ€gi-daÌ€ga-laÌ( canari asseoir canari Ã  )daÌ€gasigidagala.
daÌgÉ›,daÌgÉ›( bouche blanc )daÌjÉ›.daÌgÉ›.
dagÉ›,daÌgÉ›( bouche blanc )daÌjÉ›.daÌgÉ›.
dagÃ¨,daÌgÉ›( bouche blanc )daÌjÉ›.daÌgÉ›.
daÌgÉ›lÉ›kÉ›,daÌgÉ›lÉ›kÉ›( bouche )daÌgwÉ›lÉ›kÉ›;daÌgalaka.
dagÉ›lÉ›kÉ›,daÌgÉ›lÉ›kÉ›( bouche )daÌgwÉ›lÉ›kÉ›;daÌgalaka.
dagÃ¨lÃ¨kÃ¨,daÌgÉ›lÉ›kÉ›( bouche )daÌgwÉ›lÉ›kÉ›;daÌgalaka.
daÌgÉ›lÉ›n,daÌgÉ›lÉ›n( bouche difficile )daÌgwÉ›lÉ›n.
dagÉ›lÉ›n,daÌgÉ›lÉ›n( bouche difficile )daÌgwÉ›lÉ›n.
dagÃ¨lÃ¨n,daÌgÉ›lÉ›n( bouche difficile )daÌgwÉ›lÉ›n.
daÌgeÌ€n,daÌgeÌ€n( bouche )vr.daÌgweÌ€n.
dagen,daÌgeÌ€n( bouche )vr.daÌgweÌ€n.
daÌgÉ›n,daÌgÉ›n( bouche aiguiser )vt.daÌgwÉ›n.
dagÉ›n,daÌgÉ›n( bouche aiguiser )vt.daÌgwÉ›n.
dagÃ¨n,daÌgÉ›n( bouche aiguiser )vt.daÌgwÉ›n.
daÌgÉ›nnan,daÌgÉ›nnan( aiguiser [ bouche aiguiser ] *instrumental )daÌgwÉ›nnan.
dagÉ›nnan,daÌgÉ›nnan( aiguiser [ bouche aiguiser ] *instrumental )daÌgwÉ›nnan.
dagÃ¨nnan,daÌgÉ›nnan( aiguiser [ bouche aiguiser ] *instrumental )daÌgwÉ›nnan.
daÌgeren,daÌgeren( bouche bouchÃ© )daÌgweren.
dageren,daÌgeren( bouche bouchÃ© )daÌgweren.
dagi-dagi,Dagi-Dagiâ†’ÌŒ
daÌgÉ”bÉ›,daÌgÉ”bÉ›( bouche )daÌkÉ”bÉ›.
dagÉ”bÉ›,daÌgÉ”bÉ›( bouche )daÌkÉ”bÉ›.
dagÃ²bÃ¨,daÌgÉ”bÉ›( bouche )daÌkÉ”bÉ›.
daÌgosi,daÌgosi( bouche battre )
dagosi,daÌgosi( bouche battre )
daÌgoÌ€si,daÌgoÌ€si( bouche battre )vt.daÌgÉ”Ì€si.
daÌgÉ”Ì€si,daÌgÉ”Ì€si( bouche battre )vt.daÌgoÌ€si.daÌgÉ”Ì€si.
dagÉ”si,daÌgÉ”Ì€si( bouche battre )vt.daÌgoÌ€si.daÌgÉ”Ì€si.
dagÃ²si,daÌgÉ”Ì€si( bouche battre )vt.daÌgoÌ€si.daÌgÉ”Ì€si.
daÌgu,daÌgu( bouche joindre )vt.daÌgun.daÌgu.
dagu,daÌgu( bouche joindre )vt.daÌgun.daÌgu.
daÌgun,daÌgun( bouche joindre )vt.daÌgu.
dagun,daÌgun( bouche joindre )vt.daÌgu.
daÌgunnifÉ›n,daÌgunnifÉ›n( bouche joindre *nom d'action chose )
dagunnifÉ›n,daÌgunnifÉ›n( bouche joindre *nom d'action chose )
dagunnifÃ¨n,daÌgunnifÉ›n( bouche joindre *nom d'action chose )
daÌ€gwan,daÌ€gwan( chanvre gombo )daÌ€gan.daÌ€gwan.
dagwan,daÌ€gwan( chanvre gombo )daÌ€gan.daÌ€gwan.
daÌgwannan,daÌgwannan( bouche chauffer *instrumental )daÌgannan.daÌgwannan.
dagwannan,daÌgwannan( bouche chauffer *instrumental )daÌgannan.daÌgwannan.
daÌgwaran,daÌgwaran( bouche entraver )daÌgaran.daÌgwaran.
dagwaran,daÌgwaran( bouche entraver )daÌgaran.daÌgwaran.
daÌgwÉ›lÉ›kÉ›,daÌgwÉ›lÉ›kÉ›( bouche )daÌgÉ›lÉ›kÉ›.daÌgwÉ›lÉ›kÉ›;daÌgalaka.
dagwÉ›lÉ›kÉ›,daÌgwÉ›lÉ›kÉ›( bouche )daÌgÉ›lÉ›kÉ›.daÌgwÉ›lÉ›kÉ›;daÌgalaka.
dagwÃ¨lÃ¨kÃ¨,daÌgwÉ›lÉ›kÉ›( bouche )daÌgÉ›lÉ›kÉ›.daÌgwÉ›lÉ›kÉ›;daÌgalaka.
daÌgwÉ›lÉ›n,daÌgwÉ›lÉ›n( bouche difficile )daÌgÉ›lÉ›n.daÌgwÉ›lÉ›n.
dagwÉ›lÉ›n,daÌgwÉ›lÉ›n( bouche difficile )daÌgÉ›lÉ›n.daÌgwÉ›lÉ›n.
dagwÃ¨lÃ¨n,daÌgwÉ›lÉ›n( bouche difficile )daÌgÉ›lÉ›n.daÌgwÉ›lÉ›n.
daÌgweÌ€n,daÌgweÌ€n( bouche )vr.daÌgeÌ€n.daÌgweÌ€n.
dagwen,daÌgweÌ€n( bouche )vr.daÌgeÌ€n.daÌgweÌ€n.
daÌgwÉ›n,daÌgwÉ›n( bouche aiguiser )vt.daÌgÉ›n.daÌgwÉ›n.
dagwÉ›n,daÌgwÉ›n( bouche aiguiser )vt.daÌgÉ›n.daÌgwÉ›n.
dagwÃ¨n,daÌgwÉ›n( bouche aiguiser )vt.daÌgÉ›n.daÌgwÉ›n.
daÌgwÉ›nnan,daÌgwÉ›nnan( aiguiser [ bouche aiguiser ] *instrumental )daÌgÉ›nnan.daÌgwÉ›nnan.
dagwÉ›nnan,daÌgwÉ›nnan( aiguiser [ bouche aiguiser ] *instrumental )daÌgÉ›nnan.daÌgwÉ›nnan.
dagwÃ¨nnan,daÌgwÉ›nnan( aiguiser [ bouche aiguiser ] *instrumental )daÌgÉ›nnan.daÌgwÉ›nnan.
daÌgweren,daÌgweren( bouche bouchÃ© )daÌgeren.daÌgweren.
dagweren,daÌgweren( bouche bouchÃ© )daÌgeren.daÌgweren.
daÌhiÌ€rimÉ›,daÌhiÌ€rimÉ›â†’ÌŒâ†’ 34daÌyiÌ€rimÉ›.Ar. dara:him 'drachmes'
dahirimÉ›,daÌhiÌ€rimÉ›â†’ÌŒâ†’ 34daÌyiÌ€rimÉ›.Ar. dara:him 'drachmes'
dahirimÃ¨,daÌhiÌ€rimÉ›â†’ÌŒâ†’ 34daÌyiÌ€rimÉ›.Ar. dara:him 'drachmes'
dahomÉ›,DahomÉ›â†’ÌŒ
dahomÃ¨,DahomÉ›â†’ÌŒ
daÌja,daÌja( bouche rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] )daÌdiya.daÌja.
daja,daÌja( bouche rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] )daÌdiya.daÌja.
daÌjaÌ€,daÌjaÌ€( bouche sÃ©cher )vt.
daÌjalan,daÌjalan( bouche sec )
dajalan,daÌjalan( bouche sec )
daÌ€jan,daÌ€jan( chanvre long )
dajan,daÌ€jan( chanvre long )
daÌje,daÌje( bouche se.taire )daÌde.daÌden.
daje,daÌje( bouche se.taire )daÌde.daÌden.
daÌjeÌ€,daÌjeÌ€( bouche se.taire )vr.daÌdeÌ€.daÌdeÌ€n.
daÌjÉ›,daÌjÉ›( bouche blanc )daÌgÉ›.
dajÉ›,daÌjÉ›( bouche blanc )daÌgÉ›.
dajÃ¨,daÌjÉ›( bouche blanc )daÌgÉ›.
daÌjÉ›Ì€,daÌjÉ›Ì€( bouche rater )vt.
daÌji,daÌjiâ†’ÌŒâ†’ 26vt.
daji,daÌjiâ†’ÌŒâ†’ 26vt.
daÌjibÉ”n,daÌjibÉ”n( salive [ bouche eau ] rÃ©pandre )
dajibÉ”n,daÌjibÉ”n( salive [ bouche eau ] rÃ©pandre )
dajibÃ²n,daÌjibÉ”n( salive [ bouche eau ] rÃ©pandre )
daÌjifolofolo,daÌjifolofolo( salive [ bouche eau ] abandonner )
dajifolofolo,daÌjifolofolo( salive [ bouche eau ] abandonner )
daÌjiÌ€gin,daÌjiÌ€gin( bouche descendre )vt.
dajigin,daÌjiÌ€gin( bouche descendre )vt.
daÌjikanga,daÌjikanga( salive [ bouche eau ] Ã©cume )
dajikanga,daÌjikanga( salive [ bouche eau ] Ã©cume )
daÌjinÉ›,daÌjinÉ›( bouche esprit )
dajinÉ›,daÌjinÉ›( bouche esprit )
dajinÃ¨,daÌjinÉ›( bouche esprit )
daÌjiÌ€ra,daÌjiÌ€ra( bouche montrer )daÌyiÌ€ra.
dajira,daÌjiÌ€ra( bouche montrer )daÌyiÌ€ra.
daÌjÉ”Ì€,daÌjÉ”Ì€( bouche dresser )vr.
dajÉ”,daÌjÉ”Ì€( bouche dresser )vr.
dajÃ²,daÌjÉ”Ì€( bouche dresser )vr.
daÌjugu,daÌjugu( bouche mÃ©chant )
dajugu,daÌjugu( bouche mÃ©chant )
daÌjukÉ”rÉ”kuma,daÌjukÉ”rÉ”kuma( bouche derriÃ¨re sous parole )
dajukÉ”rÉ”kuma,daÌjukÉ”rÉ”kuma( bouche derriÃ¨re sous parole )
dajukÃ²rÃ²kuma,daÌjukÉ”rÉ”kuma( bouche derriÃ¨re sous parole )
daÌjuru,daÌjuru( bouche corde )
dajuru,daÌjuru( bouche corde )
daÌkabana,daÌkabana( bouche s'Ã©tonner *agent permanent )
dakabana,daÌkabana( bouche s'Ã©tonner *agent permanent )
daÌkabanamÉ”gÉ”,daÌkabanamÉ”gÉ”( extraordinaire [ bouche s'Ã©tonner *agent permanent ] homme )
dakabanamÉ”gÉ”,daÌkabanamÉ”gÉ”( extraordinaire [ bouche s'Ã©tonner *agent permanent ] homme )
dakabanamÃ²gÃ²,daÌkabanamÉ”gÉ”( extraordinaire [ bouche s'Ã©tonner *agent permanent ] homme )
daÌkajaalaÌ€,DaÌkajaalaÌ€â†’ÌŒDaÌkajaalaÌ€n;DaÌkajaanaÌ€.
dakajaala,DaÌkajaalaÌ€â†’ÌŒDaÌkajaalaÌ€n;DaÌkajaanaÌ€.
daÌkajaalaÌ€n,DaÌkajaalaÌ€nâ†’ÌŒDaÌkajaalaÌ€.DaÌkajaanaÌ€.
dakajaalan,DaÌkajaalaÌ€nâ†’ÌŒDaÌkajaalaÌ€.DaÌkajaanaÌ€.
daÌkajaanaÌ€,DaÌkajaanaÌ€â†’ÌŒDaÌkajaalaÌ€.DaÌkajaalaÌ€n.
dakajaana,DaÌkajaanaÌ€â†’ÌŒDaÌkajaalaÌ€.DaÌkajaalaÌ€n.
daÌkala,daÌkala( bouche tige )daÌkalama.
dakala,daÌkala( bouche tige )daÌkalama.
daÌkalama,daÌkalama( bouche tige *comme de )Voir entrÃ©e principale :daÌkala.
dakalama,daÌkalama( bouche tige *comme de )Voir entrÃ©e principale :daÌkala.
daÌkalan,daÌkalan( bouche coudre )Voir entrÃ©e principale :daÌkala.
dakalan,daÌkalan( bouche coudre )Voir entrÃ©e principale :daÌkala.
daÌkamana,daÌkamana( bouche s'Ã©tonner *agent permanent )daÌkabana.daÌkamana.
dakamana,daÌkamana( bouche s'Ã©tonner *agent permanent )daÌkabana.daÌkamana.
daÌkan,daÌkan( crÃ©ation sur )
dakan,daÌkan( crÃ©ation sur )
daÌkankun,daÌkankun( bouche sur tÃªte )
dakankun,daÌkankun( bouche sur tÃªte )
daÌkanma,daÌkanma( destin [ crÃ©ation sur ] *comme de )
dakanma,daÌkanma( destin [ crÃ©ation sur ] *comme de )
daÌkantigi,daÌkantigi( destin [ crÃ©ation sur ] maÃ®tre )
dakantigi,daÌkantigi( destin [ crÃ©ation sur ] maÃ®tre )
dakar,Dakarâ†’ÌŒDaÌkaro.Dakaru;Dakari.
dakari,Dakariâ†’ÌŒDaÌkaro.Dakaru;Dakar.
daÌkari,daÌkari( bouche casser )vt.
dakari,daÌkari( bouche casser )vt.
daÌkaro,DaÌkaroâ†’ÌŒâ†’n.prop : 1Dakaru;Dakari;Dakar.
dakaro,DaÌkaroâ†’ÌŒâ†’n.prop : 1Dakaru;Dakari;Dakar.
dakaru,Dakaruâ†’ÌŒDaÌkaro.Dakari;Dakar.
daÌkasa,daÌkasa( bouche odeur )
dakasa,daÌkasa( bouche odeur )
daÌkawuli,daÌkawuli( poser *infinitif se.lever )
dakawuli,daÌkawuli( poser *infinitif se.lever )
daÌkawuliteri,daÌkawuliteri( ami.intime [ poser *infinitif se.lever ] ami )
dakawuliteri,daÌkawuliteri( ami.intime [ poser *infinitif se.lever ] ami )
daÌkÉ›nÉ›,daÌkÉ›nÉ›( bouche clartÃ© )
dakÉ›nÉ›,daÌkÉ›nÉ›( bouche clartÃ© )
dakÃ¨nÃ¨,daÌkÉ›nÉ›( bouche clartÃ© )
daÌkÉ›É²É›,daÌkÉ›É²É›( bouche Ã©galiser )vt.daÌkÉ›nyÉ›.
dakÉ›É²É›,daÌkÉ›É²É›( bouche Ã©galiser )vt.daÌkÉ›nyÉ›.
dakÃ¨nyÃ¨,daÌkÉ›É²É›( bouche Ã©galiser )vt.daÌkÉ›nyÉ›.
daÌkÉ›nÉ›maya,daÌkÉ›nÉ›maya( poser clartÃ© *Ã  *abstractif )daÌnkÉ›nÉ›maya.daÌkÉ›nÉ›maya.
dakÉ›nÉ›maya,daÌkÉ›nÉ›maya( poser clartÃ© *Ã  *abstractif )daÌnkÉ›nÉ›maya.daÌkÉ›nÉ›maya.
dakÃ¨nÃ¨maya,daÌkÉ›nÉ›maya( poser clartÃ© *Ã  *abstractif )daÌnkÉ›nÉ›maya.daÌkÉ›nÉ›maya.
daÌkÉ›nyÉ›,daÌkÉ›nyÉ›( bouche Ã©galiser )vt.Voir entrÃ©e principale :daÌkÉ›É²É›.
dakÉ›nyÉ›,daÌkÉ›nyÉ›( bouche Ã©galiser )vt.Voir entrÃ©e principale :daÌkÉ›É²É›.
dakÃ¨nyÃ¨,daÌkÉ›nyÉ›( bouche Ã©galiser )vt.Voir entrÃ©e principale :daÌkÉ›É²É›.
daÌko,daÌko( crÃ©er affaire )
dako,daÌko( crÃ©er affaire )
daÌkÉ”bÉ›,daÌkÉ”bÉ›( bouche )Voir entrÃ©e principale :daÌgÉ”bÉ›.
dakÉ”bÉ›,daÌkÉ”bÉ›( bouche )Voir entrÃ©e principale :daÌgÉ”bÉ›.
dakÃ²bÃ¨,daÌkÉ”bÉ›( bouche )Voir entrÃ©e principale :daÌgÉ”bÉ›.
daÌkobÉ”rÉ”si,daÌkobÉ”rÉ”si( bouche laver brosse )
dakobÉ”rÉ”si,daÌkobÉ”rÉ”si( bouche laver brosse )
dakobÃ²rÃ²si,daÌkobÉ”rÉ”si( bouche laver brosse )
daÌkojugu,daÌkojugu( crÃ©er affaire mÃ©chant )
dakojugu,daÌkojugu( crÃ©er affaire mÃ©chant )
daÌkolo,daÌkolo( bouche os )
dakolo,daÌkolo( bouche os )
daÌkolon,daÌkolon( bouche usagÃ© )
dakolon,daÌkolon( bouche usagÃ© )
daÌkÉ”lÉ”sila,daÌkÉ”lÉ”sila( bouche surveiller *agent permanent )
dakÉ”lÉ”sila,daÌkÉ”lÉ”sila( bouche surveiller *agent permanent )
dakÃ²lÃ²sila,daÌkÉ”lÉ”sila( bouche surveiller *agent permanent )
daÌkÉ”nkÉ”n,daÌkÉ”nkÉ”n( bouche frapper )vt.
dakÉ”nkÉ”n,daÌkÉ”nkÉ”n( bouche frapper )vt.
dakÃ²nkÃ²n,daÌkÉ”nkÉ”n( bouche frapper )vt.
daÌkÉ”nÉ”na,daÌkÉ”nÉ”na( bouche ventre *nom de lieu )
dakÉ”nÉ”na,daÌkÉ”nÉ”na( bouche ventre *nom de lieu )
dakÃ²nÃ²na,daÌkÉ”nÉ”na( bouche ventre *nom de lieu )
daÌkÉ”rÉ”bÉ”,daÌkÉ”rÉ”bÉ”( bouche dessous sortir )vt.
dakÉ”rÉ”bÉ”,daÌkÉ”rÉ”bÉ”( bouche dessous sortir )vt.
dakÃ²rÃ²bÃ²,daÌkÉ”rÉ”bÉ”( bouche dessous sortir )vt.
daÌkÉ”rÉ”bÉ”la,daÌkÉ”rÉ”bÉ”la( chercher.querelle [ bouche dessous sortir ] *agent permanent )
dakÉ”rÉ”bÉ”la,daÌkÉ”rÉ”bÉ”la( chercher.querelle [ bouche dessous sortir ] *agent permanent )
dakÃ²rÃ²bÃ²la,daÌkÉ”rÉ”bÉ”la( chercher.querelle [ bouche dessous sortir ] *agent permanent )
daÌkÉ”rÉ”doÌ€n,daÌkÉ”rÉ”doÌ€n( bouche dessous entrer )vt.
dakÉ”rÉ”don,daÌkÉ”rÉ”doÌ€n( bouche dessous entrer )vt.
dakÃ²rÃ²don,daÌkÉ”rÉ”doÌ€n( bouche dessous entrer )vt.
daÌkoron,daÌkoron( bouche cerner )vt.
dakoron,daÌkoron( bouche cerner )vt.
daÌkÉ”rÉ”taÌ€,daÌkÉ”rÉ”taÌ€( bouche dessous prendre )vt.
dakÉ”rÉ”ta,daÌkÉ”rÉ”taÌ€( bouche dessous prendre )vt.
dakÃ²rÃ²ta,daÌkÉ”rÉ”taÌ€( bouche dessous prendre )vt.
daÌkosafunÉ›,daÌkosafunÉ›( bouche laver savon )
dakosafunÉ›,daÌkosafunÉ›( bouche laver savon )
dakosafunÃ¨,daÌkosafunÉ›( bouche laver savon )
daÌku,daÌku( bouche queue )
daku,daÌku( bouche queue )
daÌ€kumu,daÌ€kumu( chanvre aigre )
dakumu,daÌ€kumu( chanvre aigre )
daÌkun,daÌkun( bouche tÃªte )
dakun,daÌkun( bouche tÃªte )
daÌkurun,daÌkurun( bouche court )
dakurun,daÌkurun( bouche court )
daÌkuruÉ²a,daÌkuruÉ²a( bouche plier fois )daÌkuruÉ²É›.daÌkuruÉ²a.
dakuruÉ²a,daÌkuruÉ²a( bouche plier fois )daÌkuruÉ²É›.daÌkuruÉ²a.
dakurunya,daÌkuruÉ²a( bouche plier fois )daÌkuruÉ²É›.daÌkuruÉ²a.
daÌkuruÉ²É›,daÌkuruÉ²É›( bouche plier fois )daÌkuruÉ²a.
dakuruÉ²É›,daÌkuruÉ²É›( bouche plier fois )daÌkuruÉ²a.
dakurunyÃ¨,daÌkuruÉ²É›( bouche plier fois )daÌkuruÉ²a.
daÌkurunkan,daÌkurunkan( bouche court cou )
dakurunkan,daÌkurunkan( bouche court cou )
dakuwo,Dakuwoâ†’ÌŒDÉ›na(Agriculteurs. Beaucoup sont chrÃ©tiens.)
daÌla,daÌla( bouche Ã  )daÌrÉ”.
dala,daÌla( bouche Ã  )daÌrÉ”.
daÌ€la,daÌ€laâ†’ÌŒâ†’ 24biÌ€la;dlaÌ€.
dalaba,Dalabaâ†’ÌŒ
daÌlabÉ›Ì€n,daÌlabÉ›Ì€n( bouche prÃ©parer [ *causatif se.rencontrer ] )vt.daÌbÉ›Ì€n.
dalabÉ›n,daÌlabÉ›Ì€n( bouche prÃ©parer [ *causatif se.rencontrer ] )vt.daÌbÉ›Ì€n.
dalabÃ¨n,daÌlabÉ›Ì€n( bouche prÃ©parer [ *causatif se.rencontrer ] )vt.daÌbÉ›Ì€n.
daÌlabi,daÌlabi( bouche remplacer )vt.
dalabi,daÌlabi( bouche remplacer )vt.
daÌlabÉ”,daÌlabÉ”( bouche faire.sortir [ *causatif sortir ] )vt.
dalabÉ”,daÌlabÉ”( bouche faire.sortir [ *causatif sortir ] )vt.
dalabÃ²,daÌlabÉ”( bouche faire.sortir [ *causatif sortir ] )vt.
daÌlacaman,daÌlacaman( bouche.active [ bouche Ã  ] nombreux [ nombreux *adjectivateur ] )
dalacaman,daÌlacaman( bouche.active [ bouche Ã  ] nombreux [ nombreux *adjectivateur ] )
daÌlacÉ›,daÌlacÉ›( bouche ramasser [ *causatif ramasser ] )
dalacÉ›,daÌlacÉ›( bouche ramasser [ *causatif ramasser ] )
dalacÃ¨,daÌlacÉ›( bouche ramasser [ *causatif ramasser ] )
daÌlacÉ›Ì€,daÌlacÉ›Ì€( bouche ramasser [ *causatif ramasser ] )vt.
daÌladiya,daÌladiya( bouche Ã  bon.goÃ»t [ agrÃ©able *en verbe dynamique ] )
daladiya,daÌladiya( bouche Ã  bon.goÃ»t [ agrÃ©able *en verbe dynamique ] )
daÌladumuni,daÌladumuni( bouche *nom de lieu action.de.manger [ manger *nom d'action ] )
daladumuni,daÌladumuni( bouche *nom de lieu action.de.manger [ manger *nom d'action ] )
daÌlafa,daÌlafa( bouche remplir [ *causatif remplir ] )vt.
dalafa,daÌlafa( bouche remplir [ *causatif remplir ] )vt.
daÌlafÉ›gÉ›n,daÌlafÉ›gÉ›n( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafiÉ²É›;daÌlafiyÉ›n;daÌlafyÉ›n.
dalafÉ›gÉ›n,daÌlafÉ›gÉ›n( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafiÉ²É›;daÌlafiyÉ›n;daÌlafyÉ›n.
dalafÃ¨gÃ¨n,daÌlafÉ›gÉ›n( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafiÉ²É›;daÌlafiyÉ›n;daÌlafyÉ›n.
daÌlafiÉ²É›,daÌlafiÉ²É›( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafÉ›gÉ›n.daÌlafiyÉ›n;daÌlafyÉ›n.
dalafiÉ²É›,daÌlafiÉ²É›( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafÉ›gÉ›n.daÌlafiyÉ›n;daÌlafyÉ›n.
dalafinyÃ¨,daÌlafiÉ²É›( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafÉ›gÉ›n.daÌlafiyÉ›n;daÌlafyÉ›n.
daÌlafiyÉ›n,daÌlafiyÉ›n( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafÉ›gÉ›n.daÌlafiÉ²É›;daÌlafyÉ›n.
dalafiyÉ›n,daÌlafiyÉ›n( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafÉ›gÉ›n.daÌlafiÉ²É›;daÌlafyÉ›n.
dalafiyÃ¨n,daÌlafiyÉ›n( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafÉ›gÉ›n.daÌlafiÉ²É›;daÌlafyÉ›n.
daÌlafyÉ›n,daÌlafyÉ›n( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafÉ›gÉ›n.daÌlafiÉ²É›;daÌlafiyÉ›n;daÌlafyÉ›n.
dalafyÉ›n,daÌlafyÉ›n( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafÉ›gÉ›n.daÌlafiÉ²É›;daÌlafiyÉ›n;daÌlafyÉ›n.
dalafyÃ¨n,daÌlafyÉ›n( bouche.active [ bouche Ã  ] lÃ©ger )daÌlafÉ›gÉ›n.daÌlafiÉ²É›;daÌlafiyÉ›n;daÌlafyÉ›n.
daÌlagÉ›lÉ›n,daÌlagÉ›lÉ›n( bouche.active [ bouche Ã  ] difficile )daÌmagÉ›lÉ›n;daÌrÉ”gÉ›lÉ›n.
dalagÉ›lÉ›n,daÌlagÉ›lÉ›n( bouche.active [ bouche Ã  ] difficile )daÌmagÉ›lÉ›n;daÌrÉ”gÉ›lÉ›n.
dalagÃ¨lÃ¨n,daÌlagÉ›lÉ›n( bouche.active [ bouche Ã  ] difficile )daÌmagÉ›lÉ›n;daÌrÉ”gÉ›lÉ›n.
daÌlagirin,daÌlagirin( bouche.active [ bouche Ã  ] lourd )
dalagirin,daÌlagirin( bouche.active [ bouche Ã  ] lourd )
daÌlaja,daÌlaja( bouche Ã  sÃ©cheresse )daÌmaja.
dalaja,daÌlaja( bouche Ã  sÃ©cheresse )daÌmaja.
daÌlajÉ›Ì€,daÌlajÉ›Ì€( bouche rÃ©unir [ *causatif assembler ] )vt.
dalajÉ›,daÌlajÉ›Ì€( bouche rÃ©unir [ *causatif assembler ] )vt.
dalajÃ¨,daÌlajÉ›Ì€( bouche rÃ©unir [ *causatif assembler ] )vt.
daÌlajugu,daÌlajugu( bouche.active [ bouche Ã  ] mÃ©chant )
dalajugu,daÌlajugu( bouche.active [ bouche Ã  ] mÃ©chant )
daÌlakaÌ€,daÌlakaÌ€( bouche ouvrir )vr.
dalaka,daÌlakaÌ€( bouche ouvrir )vr.
daÌlakan,daÌlakan( bouche Ã  cou )daÌrÉ”kan.
dalakan,daÌlakan( bouche Ã  cou )daÌrÉ”kan.
daÌlakango,daÌlakango( voeu [ bouche Ã  cou ] dÃ©sagrÃ©able )daÌrÉ”kango.
dalakango,daÌlakango( voeu [ bouche Ã  cou ] dÃ©sagrÃ©able )daÌrÉ”kango.
daÌlakÉ›É²É›,daÌlakÉ›É²É›( bouche rendre.Ã©gal [ *causatif Ã©galiser ] )daÌlakÉ›nyÉ›.
dalakÉ›É²É›,daÌlakÉ›É²É›( bouche rendre.Ã©gal [ *causatif Ã©galiser ] )daÌlakÉ›nyÉ›.
dalakÃ¨nyÃ¨,daÌlakÉ›É²É›( bouche rendre.Ã©gal [ *causatif Ã©galiser ] )daÌlakÉ›nyÉ›.
daÌlakÉ›nyÉ›,daÌlakÉ›nyÉ›( bouche rendre.Ã©gal [ *causatif Ã©galiser ] )Voir entrÃ©e principale :daÌlakÉ›É²É›.
dalakÉ›nyÉ›,daÌlakÉ›nyÉ›( bouche rendre.Ã©gal [ *causatif Ã©galiser ] )Voir entrÃ©e principale :daÌlakÉ›É²É›.
daÌlako,daÌlako( bouche Ã  affaire )daÌrÉ”ko.
dalako,daÌlako( bouche Ã  affaire )daÌrÉ”ko.
daÌlakon,daÌlakon( bouche Ã  porte )
dalakon,daÌlakon( bouche Ã  porte )
daÌlakÉ”rÉ”bÉ”,daÌlakÉ”rÉ”bÉ”( bouche Ã  essayer [ dessous sortir ] )vt.
dalakÉ”rÉ”bÉ”,daÌlakÉ”rÉ”bÉ”( bouche Ã  essayer [ dessous sortir ] )vt.
dalakÃ²rÃ²bÃ²,daÌlakÉ”rÉ”bÉ”( bouche Ã  essayer [ dessous sortir ] )vt.
daÌlakuma,daÌlakuma( bouche Ã  parole )
dalakuma,daÌlakuma( bouche Ã  parole )
daÌlakuna,daÌlakuna( bouche.active [ bouche Ã  ] amer )daÌlakunan.
dalakuna,daÌlakuna( bouche.active [ bouche Ã  ] amer )daÌlakunan.
daÌlakunan,daÌlakunan( bouche.active [ bouche Ã  ] amer )daÌlakuna.daÌlakunan.
dalakunan,daÌlakunan( bouche.active [ bouche Ã  ] amer )daÌlakuna.daÌlakunan.
daÌlakuÌ€ru,daÌlakuÌ€ru( bouche plier [ *causatif plier ] )vt.
dalakuru,daÌlakuÌ€ru( bouche plier [ *causatif plier ] )vt.
daÌlama,daÌlama( bouche *en tant que )
dalama,daÌlama( bouche *en tant que )
daÌlamaa,daÌlamaa( bouche remuer [ *causatif toucher ] )Voir entrÃ©e principale :daÌlamaga.
dalamaa,daÌlamaa( bouche remuer [ *causatif toucher ] )Voir entrÃ©e principale :daÌlamaga.
daÌlamaÌ€a,daÌlamaÌ€a( bouche remuer [ *causatif toucher ] )vt.Voir entrÃ©e principale :daÌlamaÌ€ga.
daÌlamaga,daÌlamaga( bouche remuer [ *causatif toucher ] )daÌlamaa.
dalamaga,daÌlamaga( bouche remuer [ *causatif toucher ] )daÌlamaa.
daÌlamaÌ€ga,daÌlamaÌ€ga( bouche remuer [ *causatif toucher ] )vt.daÌlamaÌ€a.
daÌlamatÉ”,daÌlamatÉ”( bouche *en tant que *statif )
dalamatÉ”,daÌlamatÉ”( bouche *en tant que *statif )
dalamatÃ²,daÌlamatÉ”( bouche *en tant que *statif )
daÌlamÉ›lÉ›kun,daÌlamÉ›lÉ›kun( bouche *nom de lieu engloutir )
dalamÉ›lÉ›kun,daÌlamÉ›lÉ›kun( bouche *nom de lieu engloutir )
dalamÃ¨lÃ¨kun,daÌlamÉ›lÉ›kun( bouche *nom de lieu engloutir )
daÌlaminÉ›,daÌlaminÉ›( bouche maintenir [ *causatif attraper ] )
dalaminÉ›,daÌlaminÉ›( bouche maintenir [ *causatif attraper ] )
dalaminÃ¨,daÌlaminÉ›( bouche maintenir [ *causatif attraper ] )
daÌlamiÌ€nÉ›,daÌlamiÌ€nÉ›( bouche maintenir [ *causatif attraper ] )vt.
daÌlamisÉ›n,daÌlamisÉ›n( bouche.active [ bouche Ã  ] petit )
dalamisÉ›n,daÌlamisÉ›n( bouche.active [ bouche Ã  ] petit )
dalamisÃ¨n,daÌlamisÉ›n( bouche.active [ bouche Ã  ] petit )
daÌlamiÌ€sÉ›nya,daÌlamiÌ€sÉ›nya( bavard [ bouche.active [ bouche Ã  ] petit ] *abstractif )vt.
dalamisÉ›nya,daÌlamiÌ€sÉ›nya( bavard [ bouche.active [ bouche Ã  ] petit ] *abstractif )vt.
dalamisÃ¨nya,daÌlamiÌ€sÉ›nya( bavard [ bouche.active [ bouche Ã  ] petit ] *abstractif )vt.
daÌlan,daÌlan( poser *instrumental )diÌlan.dlaÌn.
dalan,daÌlan( poser *instrumental )diÌlan.dlaÌn.
daÌlandi,daÌlandi( bouche.active [ bouche Ã  ] agrÃ©able )daÌmandi;daÌrÉ”ndi.
dalandi,daÌlandi( bouche.active [ bouche Ã  ] agrÃ©able )daÌmandi;daÌrÉ”ndi.
daÌlango,daÌlango( bouche.active [ bouche Ã  ] dÃ©sagrÃ©able )daÌmango.
dalango,daÌlango( bouche.active [ bouche Ã  ] dÃ©sagrÃ©able )daÌmango.
daÌlaÉ²ini,daÌlaÉ²ini( bouche chercher [ *causatif chercher ] )
dalaÉ²ini,daÌlaÉ²ini( bouche chercher [ *causatif chercher ] )
dalanyini,daÌlaÉ²ini( bouche chercher [ *causatif chercher ] )
daÌlankolon,daÌlankolon( bouche vide [ *causatif vide ] )daÌrÉ”nkolon.
dalankolon,daÌlankolon( bouche vide [ *causatif vide ] )daÌrÉ”nkolon.
daÌlannabana,daÌlannabana( lit [ poser *instrumental ] Ã  maladie )diÌlannabana.dlaÌnnabana.
dalannabana,daÌlannabana( lit [ poser *instrumental ] Ã  maladie )diÌlannabana.dlaÌnnabana.
daÌlasaÌ€,daÌlasaÌ€( bouche faire.mourir [ *causatif mourir ] )vt.daÌrÉ”saÌ€.
dalasa,daÌlasaÌ€( bouche faire.mourir [ *causatif mourir ] )vt.daÌrÉ”saÌ€.
daÌ€lasaÉ²É”,daÌ€lasaÉ²É”( lac petit.mil [ mil ] )dlaÌ€saÉ²É”.
dalasaÉ²É”,daÌ€lasaÉ²É”( lac petit.mil [ mil ] )dlaÌ€saÉ²É”.
dalasanyÃ²,daÌ€lasaÉ²É”( lac petit.mil [ mil ] )dlaÌ€saÉ²É”.
daÌlasi,daÌlasiâ†’ÌŒâ†’ 2daÌlasiÌ€.
dalasi,daÌlasiâ†’ÌŒâ†’ 2daÌlasiÌ€.
daÌlasigi,daÌlasigi( bouche Ã  position.assise )
dalasigi,daÌlasigi( bouche Ã  position.assise )
daÌlasiÌ€gi,daÌlasiÌ€gi( bouche Ã  asseoir )vt.
daÌlasÉ”Ì€n,daÌlasÉ”Ì€n( bouche Ã  accepter )vt.
dalasÉ”n,daÌlasÉ”Ì€n( bouche Ã  accepter )vt.
dalasÃ²n,daÌlasÉ”Ì€n( bouche Ã  accepter )vt.
daÌlasuma,daÌlasuma( bouche.active [ bouche Ã  ] frais )
dalasuma,daÌlasuma( bouche.active [ bouche Ã  ] frais )
daÌlateli,daÌlateli( bouche.active [ bouche Ã  ] rapide )
dalateli,daÌlateli( bouche.active [ bouche Ã  ] rapide )
daÌlateliya,daÌlateliya( moulin.Ã .paroles [ bouche.active [ bouche Ã  ] rapide ] *abstractif )
dalateliya,daÌlateliya( moulin.Ã .paroles [ bouche.active [ bouche Ã  ] rapide ] *abstractif )
daÌli,daÌli( poser *nom d'action )
dali,daÌli( poser *nom d'action )
daliba,Dalibaâ†’ÌŒ
daÌliba,daÌliba( crÃ©ation [ crÃ©er *nom d'action ] *augmentatif )
daliba,daÌliba( crÃ©ation [ crÃ©er *nom d'action ] *augmentatif )
daÌlibana,daÌlibana( action.de.poser [ poser *nom d'action ] maladie )
dalibana,daÌlibana( action.de.poser [ poser *nom d'action ] maladie )
daÌlifini,daÌlifini( crÃ©ation [ crÃ©er *nom d'action ] tissu )
dalifini,daÌlifini( crÃ©ation [ crÃ©er *nom d'action ] tissu )
daÌ€lilu,daÌ€liluâ†’ÌŒâ†’ 110daÌ€lu.Ar. dalil 'indication'
dalilu,daÌ€liluâ†’ÌŒâ†’ 110daÌ€lu.Ar. dalil 'indication'
daÌ€liluma,daÌ€liluma( cause *comme de )daÌ€luma.
daliluma,daÌ€liluma( cause *comme de )daÌ€luma.
daÌ€liluntan,daÌ€liluntan( cause *privatif )daÌ€luntan.
daliluntan,daÌ€liluntan( cause *privatif )daÌ€luntan.
daÌ€liluya,daÌ€liluya( cause *abstractif )daÌ€luya.
daliluya,daÌ€liluya( cause *abstractif )daÌ€luya.
daliminiyÉ”mu,daliminiyÉ”muâ†’ÌŒâ†’ 2aliminiyÉ”mu.daliminiyÉ”mu.Ar. aluminium
daliminiyÃ²mu,daliminiyÉ”muâ†’ÌŒâ†’ 2aliminiyÉ”mu.daliminiyÉ”mu.Ar. aluminium
daloba,Dalobaâ†’ÌŒ
daÌ€lu,daÌ€luâ†’ÌŒdaÌ€lilu.daÌ€lu.Ar. dalil 'indication'
dalu,daÌ€luâ†’ÌŒdaÌ€lilu.daÌ€lu.Ar. dalil 'indication'
daÌ€luma,daÌ€luma( cause *comme de )daÌ€liluma.daÌ€luma.
daluma,daÌ€luma( cause *comme de )daÌ€liluma.daÌ€luma.
daÌ€luntan,daÌ€luntan( cause *privatif )daÌ€liluntan.daÌ€luntan.
daluntan,daÌ€luntan( cause *privatif )daÌ€liluntan.daÌ€luntan.
daÌ€luya,daÌ€luya( cause *abstractif )daÌ€liluya.daÌ€luya.
daluya,daÌ€luya( cause *abstractif )daÌ€liluya.daÌ€luya.
daÌma,daÌmaâ†’ÌŒâ†’ 5
dama,daÌmaâ†’ÌŒâ†’ 5
daÌ€ma,daÌ€ma( limite *Ã  )daÌ€nma.
daÌmaÌ€da,daÌmaÌ€da( bouche incliner [ *connecteur poser ] )vr.
damada,daÌmaÌ€da( bouche incliner [ *connecteur poser ] )vr.
daÌ€mada,daÌ€mada( puits.de.mine.d'or bouche )Voir entrÃ©e principale :daÌ€manda.
daÌmadama,daÌmadamaâ†’ÌŒâ†’ 35
damadama,daÌmadamaâ†’ÌŒâ†’ 35
daÌ€madaÌ€ma,daÌ€madaÌ€maâ†’ÌŒdaÌ€ma-daÌ€ma.daÌ€madaÌ€ma.
daÌ€ma-daÌ€ma,daÌ€ma-daÌ€maâ†’ÌŒdaÌ€madaÌ€ma.
dama-dama,daÌ€ma-daÌ€maâ†’ÌŒdaÌ€madaÌ€ma.
daÌmadÉ”,daÌmadÉ”( nombre [ compte *comme de ] certain )daÌnmadÉ”.
damadÉ”,daÌmadÉ”( nombre [ compte *comme de ] certain )daÌnmadÉ”.
damadÃ²,daÌmadÉ”( nombre [ compte *comme de ] certain )daÌnmadÉ”.
daÌ€madÉ”nbali,daÌ€madÉ”nbali( limite [ limite *Ã  ] connaÃ®tre PTCP.NEG )
damadÉ”nbali,daÌ€madÉ”nbali( limite [ limite *Ã  ] connaÃ®tre PTCP.NEG )
damadÃ²nbali,daÌ€madÉ”nbali( limite [ limite *Ã  ] connaÃ®tre PTCP.NEG )
daÌmadÉ”nin,daÌmadÉ”nin( quelques [ nombre [ compte *comme de ] certain ] *diminutif )
damadÉ”nin,daÌmadÉ”nin( quelques [ nombre [ compte *comme de ] certain ] *diminutif )
damadÃ²nin,daÌmadÉ”nin( quelques [ nombre [ compte *comme de ] certain ] *diminutif )
daÌmagÉ›lÉ›n,daÌmagÉ›lÉ›n( bouche.active [ bouche *connecteur ] difficile )daÌlagÉ›lÉ›n.daÌrÉ”gÉ›lÉ›n.
damagÉ›lÉ›n,daÌmagÉ›lÉ›n( bouche.active [ bouche *connecteur ] difficile )daÌlagÉ›lÉ›n.daÌrÉ”gÉ›lÉ›n.
damagÃ¨lÃ¨n,daÌmagÉ›lÉ›n( bouche.active [ bouche *connecteur ] difficile )daÌlagÉ›lÉ›n.daÌrÉ”gÉ›lÉ›n.
daÌmaja,daÌmaja( bouche *Ã  sÃ©cheresse )Voir entrÃ©e principale :daÌlaja.
damaja,daÌmaja( bouche *Ã  sÃ©cheresse )Voir entrÃ©e principale :daÌlaja.
daÌmajalan,daÌmajalan( sec )ntaÌmajalan.
damajalan,daÌmajalan( sec )ntaÌmajalan.
daÌmajatÉ”,daÌmajatÉ”( bouche *comme de sÃ©cher *statif )
damajatÉ”,daÌmajatÉ”( bouche *comme de sÃ©cher *statif )
damajatÃ²,daÌmajatÉ”( bouche *comme de sÃ©cher *statif )
daÌ€majira,daÌ€majira( limite [ limite *Ã  ] montrer )daÌ€mayira.
damajira,daÌ€majira( limite [ limite *Ã  ] montrer )daÌ€mayira.
daÌmakasi,daÌmakasi( bouche plaindre [ *connecteur pleurer ] )
damakasi,daÌmakasi( bouche plaindre [ *connecteur pleurer ] )
daÌmakaÌ€si,daÌmakaÌ€si( bouche plaindre [ *connecteur pleurer ] )
daÌ€makÉ›É²É›,daÌ€makÉ›É²É›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
damakÉ›É²É›,daÌ€makÉ›É²É›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
damakÃ¨nyÃ¨,daÌ€makÉ›É²É›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
daÌ€makÉ›nyÉ›,daÌ€makÉ›nyÉ›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›É²É›.daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
damakÉ›nyÉ›,daÌ€makÉ›nyÉ›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›É²É›.daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
daÌman,daÌmanâ†’ÌŒntaÌma;daÌma.
daman,daÌmanâ†’ÌŒntaÌma;daÌma.
daÌ€man,DaÌ€manâ†’ÌŒ
daÌ€mana,daÌ€mana( limite endroit *mental1 )daÌ€nmana;daÌ€nmanata.
damana,daÌ€mana( limite endroit *mental1 )daÌ€nmana;daÌ€nmanata.
daÌ€manata,daÌ€manata( limite endroit *mental2 )daÌ€nmanata.
damanata,daÌ€manata( limite endroit *mental2 )daÌ€nmanata.
daÌ€manda,daÌ€manda( puits.de.mine.d'or bouche )daÌ€mada.
damanda,daÌ€manda( puits.de.mine.d'or bouche )daÌ€mada.
daÌmandi,daÌmandi( bouche.active [ bouche *connecteur ] agrÃ©able )daÌlandi.daÌrÉ”ndi.
damandi,daÌmandi( bouche.active [ bouche *connecteur ] agrÃ©able )daÌlandi.daÌrÉ”ndi.
daÌmango,daÌmango( bouche *connecteur dÃ©sagrÃ©able )daÌlango.
damango,daÌmango( bouche *connecteur dÃ©sagrÃ©able )daÌlango.
daÌmaÉ²ini,daÌmaÉ²ini( bouche chercher.Ã .atteindre [ *connecteur chercher ] )vt.
damaÉ²ini,daÌmaÉ²ini( bouche chercher.Ã .atteindre [ *connecteur chercher ] )vt.
damanyini,daÌmaÉ²ini( bouche chercher.Ã .atteindre [ *connecteur chercher ] )vt.
daÌmaÉ²inikÉ›la,daÌmaÉ²inikÉ›la( quÃ©mander.de.la.nourriture [ bouche chercher.Ã .atteindre [ *connecteur chercher ] ] faire *agent permanent )
damaÉ²inikÉ›la,daÌmaÉ²inikÉ›la( quÃ©mander.de.la.nourriture [ bouche chercher.Ã .atteindre [ *connecteur chercher ] ] faire *agent permanent )
damanyinikÃ¨la,daÌmaÉ²inikÉ›la( quÃ©mander.de.la.nourriture [ bouche chercher.Ã .atteindre [ *connecteur chercher ] ] faire *agent permanent )
daÌ€manta,daÌ€mantaâ†’ÌŒdaÌ€mantan.daÌ€manta;daÌ€nmantan.
damanta,daÌ€mantaâ†’ÌŒdaÌ€mantan.daÌ€manta;daÌ€nmantan.
daÌ€mantan,daÌ€mantanâ†’ÌŒâ†’ 8daÌ€manta;daÌ€nmantan.
damantan,daÌ€mantanâ†’ÌŒâ†’ 8daÌ€manta;daÌ€nmantan.
damasi,Damasiâ†’ÌŒ
daÌ€matÉ›mÉ›,daÌ€matÉ›mÉ›( limite [ limite *Ã  ] passer )daÌ€nmatÉ›mÉ›.
damatÉ›mÉ›,daÌ€matÉ›mÉ›( limite [ limite *Ã  ] passer )daÌ€nmatÉ›mÉ›.
damatÃ¨mÃ¨,daÌ€matÉ›mÉ›( limite [ limite *Ã  ] passer )daÌ€nmatÉ›mÉ›.
daÌ€matÉ›Ì€mÉ›,daÌ€matÉ›Ì€mÉ›( limite [ limite *Ã  ] passer )daÌ€nmatÉ›Ì€mÉ›.
daÌ€mayira,daÌ€mayira( limite [ limite *Ã  ] montrer )daÌ€majira.daÌ€mayira.
damayira,daÌ€mayira( limite [ limite *Ã  ] montrer )daÌ€majira.daÌ€mayira.
daÌmiÌ€na,daÌmiÌ€na( bouche attraper )daÌmiÌ€nÉ›.daÌmiÌ€na.
damina,daÌmiÌ€na( bouche attraper )daÌmiÌ€nÉ›.daÌmiÌ€na.
daÌminÉ›,daÌminÉ›( bouche attraper )
daminÉ›,daÌminÉ›( bouche attraper )
daminÃ¨,daÌminÉ›( bouche attraper )
daÌmiÌ€nÉ›,daÌmiÌ€nÉ›( bouche attraper )daÌmiÌ€na.
damiye,damiyeâ†’ÌŒ
daÌ€miyo,daÌ€miyoâ†’ÌŒ
damiyo,daÌ€miyoâ†’ÌŒ
daÌmÉ”,daÌmÉ”( bouche fouiller )vr.
damÉ”,daÌmÉ”( bouche fouiller )vr.
damÃ²,daÌmÉ”( bouche fouiller )vr.
damu,Damuâ†’ÌŒ
daÌmuÌ€,daÌmuÌ€( bouche enduire )vt.daÌmuÌ€n.
damu,daÌmuÌ€( bouche enduire )vt.daÌmuÌ€n.
damubÉ”,damubÉ”â†’ÌŒâ†’ 1
damubÃ²,damubÉ”â†’ÌŒâ†’ 1
daÌmuguri,daÌmuguri( bouche remuer )vr.
damuguri,daÌmuguri( bouche remuer )vr.
daÌmuÌ€n,daÌmuÌ€n( bouche enduire )vt.daÌmuÌ€.daÌmuÌ€n.
damun,daÌmuÌ€n( bouche enduire )vt.daÌmuÌ€.daÌmuÌ€n.
daÌmunu,daÌmunu( bouche tourner )vr.
damunu,daÌmunu( bouche tourner )vr.
daÌn,daÌnâ†’ÌŒVoir entrÃ©e principale :daÌ.
dan,daÌnâ†’ÌŒVoir entrÃ©e principale :daÌ.
daÌ€n,daÌ€nâ†’ÌŒâ†’ 269
daÌna,daÌnaâ†’ÌŒâ†’ 64
dana,daÌnaâ†’ÌŒâ†’ 64
daÌÉ²a,daÌÉ²a( poser fois )daÌÉ²É›.daÌÉ²a.
daÉ²a,daÌÉ²a( poser fois )daÌÉ²É›.daÌÉ²a.
danya,daÌÉ²a( poser fois )daÌÉ²É›.daÌÉ²a.
daÌ€na,daÌ€naâ†’ÌŒdaÌ€anÉ›.daÌ€ana.
dana,daÌ€naâ†’ÌŒdaÌ€anÉ›.daÌ€ana.
daÌ€najugu,daÌ€najugu( comportement mÃ©chant )daÌ€anÉ›jugu.daÌ€anajugu;daÌ€najugu.
danajugu,daÌ€najugu( comportement mÃ©chant )daÌ€anÉ›jugu.daÌ€anajugu;daÌ€najugu.
daÌnan,daÌnanâ†’ÌŒ
danan,daÌnanâ†’ÌŒ
daÌ€Å‹aniya,daÌ€Å‹aniyaâ†’ÌŒâ†’ 2daÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
daÅ‹aniya,daÌ€Å‹aniyaâ†’ÌŒâ†’ 2daÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
daÌnanjugu,daÌnanjugu( mÃ©chant )
dananjugu,daÌnanjugu( mÃ©chant )
daÌnaya,daÌnaya( foi [ poser *je Ã  ] *abstractif )daÌnnaya.daÌnaya.
danaya,daÌnaya( foi [ poser *je Ã  ] *abstractif )daÌnnaya.daÌnaya.
danba,Danbaâ†’ÌŒ
daÌ€nbaÌ,DaÌ€nbaÌâ†’ÌŒ
danba,DaÌ€nbaÌâ†’ÌŒ
daÌnbaa,daÌnbaa( crÃ©er *agent occasionnel )daÌbaa.daÌbaga;daÌnbaga;daÌnbaa.
danbaa,daÌnbaa( crÃ©er *agent occasionnel )daÌbaa.daÌbaga;daÌnbaga;daÌnbaa.
daÌnbaga,daÌnbaga( crÃ©er *agent occasionnel )daÌbaa.daÌbaga;daÌnbaga;daÌnbaa.
danbaga,daÌnbaga( crÃ©er *agent occasionnel )daÌbaa.daÌbaga;daÌnbaga;daÌnbaa.
danbana,Danbanaâ†’ÌŒ
daÌ€nbe,daÌ€nbeâ†’ÌŒâ†’ 205
danbe,daÌ€nbeâ†’ÌŒâ†’ 205
daÌ€nbele,DaÌ€nbeleâ†’ÌŒDeÌ€nbele.DaÌ€nbÉ›lÉ›.
danbele,DaÌ€nbeleâ†’ÌŒDeÌ€nbele.DaÌ€nbÉ›lÉ›.
daÌ€nbÉ›lÉ›,DaÌ€nbÉ›lÉ›â†’ÌŒDeÌ€nbele.DaÌ€nbele.
danbÉ›lÉ›,DaÌ€nbÉ›lÉ›â†’ÌŒDeÌ€nbele.DaÌ€nbele.
danbÃ¨lÃ¨,DaÌ€nbÉ›lÉ›â†’ÌŒDeÌ€nbele.DaÌ€nbele.
daÌ€nbilen,daÌ€nbilen( rouge )daÌ€nblen.
danbilen,daÌ€nbilen( rouge )daÌ€nblen.
daÌ€nblen,daÌ€nblen( rouge )daÌ€nbilen.daÌ€nblen.
danblen,daÌ€nblen( rouge )daÌ€nbilen.daÌ€nblen.
daÌ€nbÉ”,daÌ€nbÉ”( limite sortir )vt.
danbÉ”,daÌ€nbÉ”( limite sortir )vt.
danbÃ²,daÌ€nbÉ”( limite sortir )vt.
daÌ€ncÉ›,daÌ€ncÉ›( limite milieu )
dancÉ›,daÌ€ncÉ›( limite milieu )
dancÃ¨,daÌ€ncÉ›( limite milieu )
daÌ€ncÉ›bÉ”Ì,daÌ€ncÉ›bÉ”Ì( frontiÃ¨re [ limite milieu ] sortir )
dancÉ›bÉ”,daÌ€ncÉ›bÉ”Ì( frontiÃ¨re [ limite milieu ] sortir )
dancÃ¨bÃ²,daÌ€ncÉ›bÉ”Ì( frontiÃ¨re [ limite milieu ] sortir )
daÌnda,daÌndaâ†’ÌŒ
danda,daÌndaâ†’ÌŒ
daÌ€nda,daÌ€ndaâ†’ÌŒdÉ›Ì€ndÉ›.dÉ›Ì€ndÉ›n;dÉ›Ì€É›ndÉ›É›n;dÉ›Ì€É›ndÉ›;daÌ€nda.
dandugu,Danduguâ†’ÌŒ
daÌÉ²É›,daÌÉ²É›( poser fois )daÌÉ²a.
daÉ²É›,daÌÉ²É›( poser fois )daÌÉ²a.
danyÃ¨,daÌÉ²É›( poser fois )daÌÉ²a.
daÌÉ²É›buruju,daÌÉ²É›buruju( fois [ poser fois ] origine )
daÉ²É›buruju,daÌÉ²É›buruju( fois [ poser fois ] origine )
danyÃ¨buruju,daÌÉ²É›buruju( fois [ poser fois ] origine )
daÌÉ²É›dili,daÌÉ²É›dili( fois [ poser fois ] racine )daÌÉ²É›gili.
daÉ²É›dili,daÌÉ²É›dili( fois [ poser fois ] racine )daÌÉ²É›gili.
danyÃ¨dili,daÌÉ²É›dili( fois [ poser fois ] racine )daÌÉ²É›gili.
daÌÉ²É›gafe,daÌÉ²É›gafe( fois [ poser fois ] livre )
daÉ²É›gafe,daÌÉ²É›gafe( fois [ poser fois ] livre )
danyÃ¨gafe,daÌÉ²É›gafe( fois [ poser fois ] livre )
daÌÉ²É›gili,daÌÉ²É›gili( fois [ poser fois ] racine )daÌÉ²É›dili.daÌÉ²É›gili.
daÉ²É›gili,daÌÉ²É›gili( fois [ poser fois ] racine )daÌÉ²É›dili.daÌÉ²É›gili.
danyÃ¨gili,daÌÉ²É›gili( fois [ poser fois ] racine )daÌÉ²É›dili.daÌÉ²É›gili.
daÌÉ²É›kun,daÌÉ²É›kun( bouche devant tÃªte )
daÉ²É›kun,daÌÉ²É›kun( bouche devant tÃªte )
danyÃ¨kun,daÌÉ²É›kun( bouche devant tÃªte )
danemariki,Danemarikiâ†’ÌŒ
daÌnÉ›Ì€ri,daÌnÉ›Ì€ri( bouche )vr.
danÉ›ri,daÌnÉ›Ì€ri( bouche )vr.
danÃ¨ri,daÌnÉ›Ì€ri( bouche )vr.
daÌÉ²É›sÉ›bÉ›n,daÌÉ²É›sÉ›bÉ›n( fois [ poser fois ] Ã©crit )
daÉ²É›sÉ›bÉ›n,daÌÉ²É›sÉ›bÉ›n( fois [ poser fois ] Ã©crit )
danyÃ¨sÃ¨bÃ¨n,daÌÉ²É›sÉ›bÉ›n( fois [ poser fois ] Ã©crit )
daÌÉ²É›sure,daÌÉ²É›sure( fois [ poser fois ] abandonnÃ© )
daÉ²É›sure,daÌÉ²É›sure( fois [ poser fois ] abandonnÃ© )
danyÃ¨sure,daÌÉ²É›sure( fois [ poser fois ] abandonnÃ© )
daÌ€nfara,daÌ€nfara( limite diviser )
danfara,daÌ€nfara( limite diviser )
daÌ€nfaÌra,daÌ€nfaÌra( limite diviser )vt.
daÌ€nfaransi,daÌ€nfaransiâ†’ÌŒ
danfaransi,daÌ€nfaransiâ†’ÌŒ
daÌnfÉ›n,daÌnfÉ›n( crÃ©er chose )Voir entrÃ©e principale :daÌfÉ›n.
danfÉ›n,daÌnfÉ›n( crÃ©er chose )Voir entrÃ©e principale :daÌfÉ›n.
danfÃ¨n,daÌnfÉ›n( crÃ©er chose )Voir entrÃ©e principale :daÌfÉ›n.
danfin,Danfinâ†’ÌŒ
daÌ€nfin,daÌ€nfinâ†’ÌŒ
danfin,daÌ€nfinâ†’ÌŒ
daÌnga,daÌngaâ†’ÌŒâ†’ 4daÌgan.
danga,daÌngaâ†’ÌŒâ†’ 4daÌgan.
daÌ€nga,daÌ€ngaâ†’ÌŒdaÌ€an.daÌ€nga.
daÌ€ngaba,daÌ€ngaba( arbre.Afzelia.africana *augmentatif )Voir entrÃ©e principale :daÌ€ganba.
dangaba,daÌ€ngaba( arbre.Afzelia.africana *augmentatif )Voir entrÃ©e principale :daÌ€ganba.
daÌngaden,daÌngaden( malÃ©diction enfant )
dangaden,daÌngaden( malÃ©diction enfant )
daÌngadenya,daÌngadenya( maudit [ malÃ©diction enfant ] *abstractif )vt.
dangadenya,daÌngadenya( maudit [ malÃ©diction enfant ] *abstractif )vt.
daÌ€ngala,daÌ€ngalaâ†’ÌŒâ†’ 2daÌ€nkalan.daÌ€nkaran;daÌ€ngala.
dangala,daÌ€ngalaâ†’ÌŒâ†’ 2daÌ€nkalan.daÌ€nkaran;daÌ€ngala.
daÌngalikuma,daÌngalikuma( maudire *nom d'action parole )
dangalikuma,daÌngalikuma( maudire *nom d'action parole )
daÌngan,daÌnganâ†’ÌŒdaÌnkan.daÌngan.
dangan,daÌnganâ†’ÌŒdaÌnkan.daÌngan.
daÌ€nganin,daÌ€nganin( arbre.Afzelia.africana *diminutif )Voir entrÃ©e principale :daÌ€gannin.
danganin,daÌ€nganin( arbre.Afzelia.africana *diminutif )Voir entrÃ©e principale :daÌ€gannin.
dangasa,Dangasaâ†’ÌŒDankasa.
daÌ€ngatÉ”,daÌ€ngatÉ”( malpropre *statif )
dangatÉ”,daÌ€ngatÉ”( malpropre *statif )
dangatÃ²,daÌ€ngatÉ”( malpropre *statif )
daÌ€ngatÉ”ya,daÌ€ngatÉ”ya( sale [ malpropre *statif ] *abstractif )
dangatÉ”ya,daÌ€ngatÉ”ya( sale [ malpropre *statif ] *abstractif )
dangatÃ²ya,daÌ€ngatÉ”ya( sale [ malpropre *statif ] *abstractif )
daÌ€ngaya,daÌ€ngaya( malpropre *abstractif )
dangaya,daÌ€ngaya( malpropre *abstractif )
daÌ€ngo,"DaÌ€ngoâ†’ÌŒKeyita(AncÃªtre - Kabala Sinbon, petit-fils Ase Bilali.)"
dango,"DaÌ€ngoâ†’ÌŒKeyita(AncÃªtre - Kabala Sinbon, petit-fils Ase Bilali.)"
daÌÉ²ini,daÌÉ²ini( bouche chercher )vt.
daÉ²ini,daÌÉ²ini( bouche chercher )vt.
danyini,daÌÉ²ini( bouche chercher )vt.
daÌ€nka,daÌ€nkaâ†’ÌŒ
danka,daÌ€nkaâ†’ÌŒ
daÌ€nkalan,daÌ€nkalanâ†’ÌŒâ†’ 3daÌ€nkaran;daÌ€ngala.
dankalan,daÌ€nkalanâ†’ÌŒâ†’ 3daÌ€nkaran;daÌ€ngala.
daÌ€nkalankule,daÌ€nkalankule( vipÃ¨re.heurtante hurler )daÌ€nkarankule.
dankalankule,daÌ€nkalankule( vipÃ¨re.heurtante hurler )daÌ€nkarankule.
daÌnkan,daÌnkanâ†’ÌŒâ†’ 50daÌngan.
dankan,daÌnkanâ†’ÌŒâ†’ 50daÌngan.
daÌ€nkan,daÌ€nkan( limite cou )
daÌ€nkaniya,daÌ€nkaniyaâ†’ÌŒâ†’ 1dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dankaniya,daÌ€nkaniyaâ†’ÌŒâ†’ 1dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
daÌnkanna,daÌnkanna( poser *je cou Ã  )
dankanna,daÌnkanna( poser *je cou Ã  )
daÌ€nkannaya,daÌ€nkannayaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dankannaya,daÌ€nkannayaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
daÌ€nkaran,daÌ€nkaranâ†’ÌŒdaÌ€nkalan.daÌ€nkaran;daÌ€ngala.
dankaran,daÌ€nkaranâ†’ÌŒdaÌ€nkalan.daÌ€nkaran;daÌ€ngala.
daÌ€nkarankule,daÌ€nkarankule( vipÃ¨re.heurtante hurler )Voir entrÃ©e principale :daÌ€nkalankule.
dankarankule,daÌ€nkarankule( vipÃ¨re.heurtante hurler )Voir entrÃ©e principale :daÌ€nkalankule.
dankari,dankariâ†’ÌŒ
daÌ€nkari,daÌ€nkari( limite casser )vt.
dankari,daÌ€nkari( limite casser )vt.
dankasa,Dankasaâ†’ÌŒVoir entrÃ©e principale :Dangasa.
daÌ€nkelen,daÌ€nkelen( dÃ©passement un )
dankelen,daÌ€nkelen( dÃ©passement un )
daÌnkÉ›nÉ›maya,daÌnkÉ›nÉ›maya( poser clartÃ© *Ã  *abstractif )daÌkÉ›nÉ›maya.
dankÉ›nÉ›maya,daÌnkÉ›nÉ›maya( poser clartÃ© *Ã  *abstractif )daÌkÉ›nÉ›maya.
dankÃ¨nÃ¨maya,daÌnkÉ›nÉ›maya( poser clartÃ© *Ã  *abstractif )daÌkÉ›nÉ›maya.
daÌ€nkÉ”nÉ”ba,daÌ€nkÉ”nÉ”ba( chanvre *augmentatif )
dankÉ”nÉ”ba,daÌ€nkÉ”nÉ”ba( chanvre *augmentatif )
dankÃ²nÃ²ba,daÌ€nkÉ”nÉ”ba( chanvre *augmentatif )
daÌ€nkÉ”rÉ”,daÌ€nkÉ”rÉ”( dÃ©passement mÃ¢le.adulte )daÌ€nkÉ”rÉ”ba.
dankÉ”rÉ”,daÌ€nkÉ”rÉ”( dÃ©passement mÃ¢le.adulte )daÌ€nkÉ”rÉ”ba.
dankÃ²rÃ²,daÌ€nkÉ”rÉ”( dÃ©passement mÃ¢le.adulte )daÌ€nkÉ”rÉ”ba.
daÌ€nkÉ”rÉ”ba,daÌ€nkÉ”rÉ”ba( dÃ©passement mÃ¢le.adulte *augmentatif )Voir entrÃ©e principale :daÌ€nkÉ”rÉ”.
dankÉ”rÉ”ba,daÌ€nkÉ”rÉ”ba( dÃ©passement mÃ¢le.adulte *augmentatif )Voir entrÃ©e principale :daÌ€nkÉ”rÉ”.
dankÃ²rÃ²ba,daÌ€nkÉ”rÉ”ba( dÃ©passement mÃ¢le.adulte *augmentatif )Voir entrÃ©e principale :daÌ€nkÉ”rÉ”.
daÌ€nkÉ”rÉ”baya,daÌ€nkÉ”rÉ”baya( vieux.solitaire [ dÃ©passement mÃ¢le.adulte *augmentatif ] *abstractif )
dankÉ”rÉ”baya,daÌ€nkÉ”rÉ”baya( vieux.solitaire [ dÃ©passement mÃ¢le.adulte *augmentatif ] *abstractif )
dankÃ²rÃ²baya,daÌ€nkÉ”rÉ”baya( vieux.solitaire [ dÃ©passement mÃ¢le.adulte *augmentatif ] *abstractif )
daÌ€nkun,daÌ€nkunâ†’ÌŒâ†’ 6daÌ€ankun.
dankun,daÌ€nkunâ†’ÌŒâ†’ 6daÌ€ankun.
daÌ€nkuÌnbeÌ€re,daÌ€nkuÌnbeÌ€re( limite genou )daÌ€n-kuÌnbeÌ€re.daÌ€nkuÌnbeÌ€re.
dankunbere,daÌ€nkuÌnbeÌ€re( limite genou )daÌ€n-kuÌnbeÌ€re.daÌ€nkuÌnbeÌ€re.
daÌ€n-kuÌnbeÌ€re,daÌ€n-kuÌnbeÌ€re( limite genou )daÌ€nkuÌnbeÌ€re.
dan-kunbere,daÌ€n-kuÌnbeÌ€re( limite genou )daÌ€nkuÌnbeÌ€re.
daÌ€nkunnaya,daÌ€nkunnayaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dankunnaya,daÌ€nkunnayaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
daÌ€nkunnayeelenbÉ”lan,daÌ€nkunnayeelenbÉ”lan( carrefour Ã  lumiÃ¨re sortir *instrumental )
dankunnayeelenbÉ”lan,daÌ€nkunnayeelenbÉ”lan( carrefour Ã  lumiÃ¨re sortir *instrumental )
dankunnayeelenbÃ²lan,daÌ€nkunnayeelenbÉ”lan( carrefour Ã  lumiÃ¨re sortir *instrumental )
daÌ€nkunntan,daÌ€nkunntan( carrefour *privatif )
dankunntan,daÌ€nkunntan( carrefour *privatif )
daÌ€nkuru,daÌ€nkuru( bosse boule )
dankuru,daÌ€nkuru( bosse boule )
daÌnma,daÌnma( bouche *comme de )Voir entrÃ©e principale :daÌma.
danma,daÌnma( bouche *comme de )Voir entrÃ©e principale :daÌma.
daÌ€nma,daÌ€nma( limite *Ã  )daÌ€ma.daÌ€nma.
daÌnmadÉ”,daÌnmadÉ”( nombre [ compte *comme de ] certain )daÌmadÉ”.daÌnmadÉ”.
danmadÉ”,daÌnmadÉ”( nombre [ compte *comme de ] certain )daÌmadÉ”.daÌnmadÉ”.
danmadÃ²,daÌnmadÉ”( nombre [ compte *comme de ] certain )daÌmadÉ”.daÌnmadÉ”.
daÌ€nmakÉ›É²É›,daÌ€nmakÉ›É²É›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›É²É›.daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
danmakÉ›É²É›,daÌ€nmakÉ›É²É›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›É²É›.daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
danmakÃ¨nyÃ¨,daÌ€nmakÉ›É²É›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›É²É›.daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
daÌ€nmakÉ›nyÉ›,daÌ€nmakÉ›nyÉ›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›É²É›.daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
danmakÉ›nyÉ›,daÌ€nmakÉ›nyÉ›( limite [ limite *Ã  ] Ã©galiser )daÌ€makÉ›É²É›.daÌ€makÉ›nyÉ›;daÌ€nmakÉ›É²É›;daÌ€nmakÉ›nyÉ›.
daÌ€nmako,daÌ€nmako( spÃ©cial [ limite *Ã  ] affaire )
danmako,daÌ€nmako( spÃ©cial [ limite *Ã  ] affaire )
daÌ€nmana,daÌ€nmana( limite endroit *mental1 )daÌ€mana.daÌ€nmana;daÌ€nmanata.
danmana,daÌ€nmana( limite endroit *mental1 )daÌ€mana.daÌ€nmana;daÌ€nmanata.
daÌ€nmanata,daÌ€nmanata( limite endroit *mental2 )daÌ€mana.daÌ€nmana.
danmanata,daÌ€nmanata( limite endroit *mental2 )daÌ€mana.daÌ€nmana.
daÌ€nmantan,daÌ€nmantanâ†’ÌŒâ†’ 4daÌ€mantan.daÌ€manta;daÌ€nmantan.
danmantan,daÌ€nmantanâ†’ÌŒâ†’ 4daÌ€mantan.daÌ€manta;daÌ€nmantan.
daÌ€nmatÉ›mÉ›,daÌ€nmatÉ›mÉ›( limite [ limite *Ã  ] passer )daÌ€matÉ›mÉ›.daÌ€nmatÉ›mÉ›.
danmatÉ›mÉ›,daÌ€nmatÉ›mÉ›( limite [ limite *Ã  ] passer )daÌ€matÉ›mÉ›.daÌ€nmatÉ›mÉ›.
danmatÃ¨mÃ¨,daÌ€nmatÉ›mÉ›( limite [ limite *Ã  ] passer )daÌ€matÉ›mÉ›.daÌ€nmatÉ›mÉ›.
daÌ€nmatÉ›Ì€mÉ›,daÌ€nmatÉ›Ì€mÉ›( limite [ limite *Ã  ] passer )daÌ€matÉ›Ì€mÉ›.daÌ€nmatÉ›Ì€mÉ›.
daÌnna,daÌnna( poser *je Ã  )
danna,daÌnna( poser *je Ã  )
daÌ€nna,daÌ€nna( limite Ã  )
daÌnnabaa,daÌnnabaa( foi [ poser *je Ã  ] *agent occasionnel )
dannabaa,daÌnnabaa( foi [ poser *je Ã  ] *agent occasionnel )
daÌnnabali,daÌnnabali( foi [ poser *je Ã  ] PTCP.NEG )
dannabali,daÌnnabali( foi [ poser *je Ã  ] PTCP.NEG )
daÌnnabaliya,daÌnnabaliya( mÃ©crÃ©ant [ foi [ poser *je Ã  ] PTCP.NEG ] *abstractif )
dannabaliya,daÌnnabaliya( mÃ©crÃ©ant [ foi [ poser *je Ã  ] PTCP.NEG ] *abstractif )
daÌ€nnaci,daÌ€nnaci( limite Ã  trait )
dannaci,daÌ€nnaci( limite Ã  trait )
daÌnnamaa,daÌnnamaa( foi [ poser *je Ã  ] homme )Voir entrÃ©e principale :daÌnnamÉ”gÉ”.
dannamaa,daÌnnamaa( foi [ poser *je Ã  ] homme )Voir entrÃ©e principale :daÌnnamÉ”gÉ”.
daÌnnamÉ”gÉ”,daÌnnamÉ”gÉ”( foi [ poser *je Ã  ] homme )daÌnnamaa.
dannamÉ”gÉ”,daÌnnamÉ”gÉ”( foi [ poser *je Ã  ] homme )daÌnnamaa.
dannamÃ²gÃ²,daÌnnamÉ”gÉ”( foi [ poser *je Ã  ] homme )daÌnnamaa.
daÌnnaÉ²É”gÉ”n,daÌnnaÉ²É”gÉ”n( foi [ poser *je Ã  ] pareil )
dannaÉ²É”gÉ”n,daÌnnaÉ²É”gÉ”n( foi [ poser *je Ã  ] pareil )
dannanyÃ²gÃ²n,daÌnnaÉ²É”gÉ”n( foi [ poser *je Ã  ] pareil )
daÌnnaÉ²É”gÉ”nya,daÌnnaÉ²É”gÉ”nya( confident [ foi [ poser *je Ã  ] pareil ] *abstractif )
dannaÉ²É”gÉ”nya,daÌnnaÉ²É”gÉ”nya( confident [ foi [ poser *je Ã  ] pareil ] *abstractif )
dannanyÃ²gÃ²nya,daÌnnaÉ²É”gÉ”nya( confident [ foi [ poser *je Ã  ] pareil ] *abstractif )
daÌ€nnaselen,daÌ€nnaselen( limite Ã  arriver *participe rÃ©sultatif )
dannaselen,daÌ€nnaselen( limite Ã  arriver *participe rÃ©sultatif )
daÌ€nnaÌtiÌ€gÉ›,daÌ€nnaÌtiÌ€gÉ›( limite Ã  couper )vr.
dannatigÉ›,daÌ€nnaÌtiÌ€gÉ›( limite Ã  couper )vr.
dannatigÃ¨,daÌ€nnaÌtiÌ€gÉ›( limite Ã  couper )vr.
daÌ€nnatigÉ›li,daÌ€nnatigÉ›li( s'expliquer [ limite Ã  couper ] *nom d'action )
dannatigÉ›li,daÌ€nnatigÉ›li( s'expliquer [ limite Ã  couper ] *nom d'action )
dannatigÃ¨li,daÌ€nnatigÉ›li( s'expliquer [ limite Ã  couper ] *nom d'action )
daÌnnatigi,daÌnnatigi( foi [ poser *je Ã  ] maÃ®tre )
dannatigi,daÌnnatigi( foi [ poser *je Ã  ] maÃ®tre )
daÌnnaya,daÌnnaya( foi [ poser *je Ã  ] *abstractif )daÌnaya.
dannaya,daÌnnaya( foi [ poser *je Ã  ] *abstractif )daÌnaya.
daÌnnayamaa,daÌnnayamaa( foi [ foi [ poser *je Ã  ] *abstractif ] homme )Voir entrÃ©e principale :daÌnnayamÉ”gÉ”.
dannayamaa,daÌnnayamaa( foi [ foi [ poser *je Ã  ] *abstractif ] homme )Voir entrÃ©e principale :daÌnnayamÉ”gÉ”.
daÌnnayamÉ”gÉ”,daÌnnayamÉ”gÉ”( foi [ foi [ poser *je Ã  ] *abstractif ] homme )daÌnnayamaa.
dannayamÉ”gÉ”,daÌnnayamÉ”gÉ”( foi [ foi [ poser *je Ã  ] *abstractif ] homme )daÌnnayamaa.
dannayamÃ²gÃ²,daÌnnayamÉ”gÉ”( foi [ foi [ poser *je Ã  ] *abstractif ] homme )daÌnnayamaa.
daÌnni,daÌnni( compter *nom d'action )
danni,daÌnni( compter *nom d'action )
daÌ€nni,daÌ€nni( semer *nom d'action )
daÌ€nnidingÉ›,daÌ€nnidingÉ›( semis [ semer *nom d'action ] trou )
dannidingÉ›,daÌ€nnidingÉ›( semis [ semer *nom d'action ] trou )
dannidingÃ¨,daÌ€nnidingÉ›( semis [ semer *nom d'action ] trou )
daÌ€nniji,daÌ€nniji( semis [ semer *nom d'action ] eau )
danniji,daÌ€nniji( semis [ semer *nom d'action ] eau )
daÌ€nnikÉ›koro,daÌ€nnikÉ›koro( semis [ semer *nom d'action ] faire calebasse )Voir entrÃ©e principale :daÌ€nnikoro.
dannikÉ›koro,daÌ€nnikÉ›koro( semis [ semer *nom d'action ] faire calebasse )Voir entrÃ©e principale :daÌ€nnikoro.
dannikÃ¨koro,daÌ€nnikÉ›koro( semis [ semer *nom d'action ] faire calebasse )Voir entrÃ©e principale :daÌ€nnikoro.
daÌ€nnikÉ›la,daÌ€nnikÉ›la( semis [ semer *nom d'action ] faire *agent permanent )
dannikÉ›la,daÌ€nnikÉ›la( semis [ semer *nom d'action ] faire *agent permanent )
dannikÃ¨la,daÌ€nnikÉ›la( semis [ semer *nom d'action ] faire *agent permanent )
daÌ€nnikÉ›lan,daÌ€nnikÉ›lan( semis [ semer *nom d'action ] faire *instrumental )
dannikÉ›lan,daÌ€nnikÉ›lan( semis [ semer *nom d'action ] faire *instrumental )
dannikÃ¨lan,daÌ€nnikÉ›lan( semis [ semer *nom d'action ] faire *instrumental )
daÌ€nnikÉ›masin,daÌ€nnikÉ›masin( semis [ semer *nom d'action ] faire machine )
dannikÉ›masin,daÌ€nnikÉ›masin( semis [ semer *nom d'action ] faire machine )
dannikÃ¨masin,daÌ€nnikÉ›masin( semis [ semer *nom d'action ] faire machine )
daÌ€nnikoro,daÌ€nnikoro( semis [ semer *nom d'action ] calebasse )daÌ€nnikÉ›koro.
dannikoro,daÌ€nnikoro( semis [ semer *nom d'action ] calebasse )daÌ€nnikÉ›koro.
daÌ€nnisanji,daÌ€nnisanji( semis [ semer *nom d'action ] pluie [ ciel eau ] )
dannisanji,daÌ€nnisanji( semis [ semer *nom d'action ] pluie [ ciel eau ] )
daÌ€nnisira,daÌ€nnisira( semis [ semer *nom d'action ] chemin )
dannisira,daÌ€nnisira( semis [ semer *nom d'action ] chemin )
daÉ²É”gÉ”,DaÉ²É”gÉ”â†’ÌŒVoir entrÃ©e principale :DaÉ²É”kÉ”.
danyÃ²gÃ²,DaÉ²É”gÉ”â†’ÌŒVoir entrÃ©e principale :DaÉ²É”kÉ”.
daÌnÉ”gÉ”,daÌnÉ”gÉ”( bouche facile )daÌnÉ”gÉ”n.
danÉ”gÉ”,daÌnÉ”gÉ”( bouche facile )daÌnÉ”gÉ”n.
danÃ²gÃ²,daÌnÉ”gÉ”( bouche facile )daÌnÉ”gÉ”n.
daÌnÉ”gÉ”n,daÌnÉ”gÉ”n( bouche facile )daÌnÉ”gÉ”.daÌnÉ”gÉ”n.
danÉ”gÉ”n,daÌnÉ”gÉ”n( bouche facile )daÌnÉ”gÉ”.daÌnÉ”gÉ”n.
danÃ²gÃ²n,daÌnÉ”gÉ”n( bouche facile )daÌnÉ”gÉ”.daÌnÉ”gÉ”n.
daÌÉ²É”gÉ”n,daÌÉ²É”gÉ”n( poser *partenaire rÃ©ciproque )
daÉ²É”gÉ”n,daÌÉ²É”gÉ”n( poser *partenaire rÃ©ciproque )
danyÃ²gÃ²n,daÌÉ²É”gÉ”n( poser *partenaire rÃ©ciproque )
daÉ²É”kÉ”,DaÉ²É”kÉ”â†’ÌŒDaÉ²É”gÉ”.
danyÃ²kÃ²,DaÉ²É”kÉ”â†’ÌŒDaÉ²É”gÉ”.
daÉ²on,DaÉ²onâ†’ÌŒ=DaÌÉ²É”?
danyon,DaÉ²onâ†’ÌŒ=DaÌÉ²É”?
daÌnÉ”rÉ”,daÌnÉ”rÉ”( bouche coller )vt.
danÉ”rÉ”,daÌnÉ”rÉ”( bouche coller )vt.
danÃ²rÃ²,daÌnÉ”rÉ”( bouche coller )vt.
daÌnpe,daÌnpeâ†’ÌŒâ†’ 1
danpe,daÌnpeâ†’ÌŒâ†’ 1
daÌnpeÌ€re,daÌnpeÌ€re( bouche )daÌnpÉ›Ì€ri;daÌnpÉ›Ì€ru.
danpere,daÌnpeÌ€re( bouche )daÌnpÉ›Ì€ri;daÌnpÉ›Ì€ru.
daÌnpÉ›Ì€ri,daÌnpÉ›Ì€ri( bouche )daÌnpeÌ€re.daÌnpÉ›Ì€ru.
danpÉ›ri,daÌnpÉ›Ì€ri( bouche )daÌnpeÌ€re.daÌnpÉ›Ì€ru.
danpÃ¨ri,daÌnpÉ›Ì€ri( bouche )daÌnpeÌ€re.daÌnpÉ›Ì€ru.
daÌnpÉ›Ì€ru,daÌnpÉ›Ì€ru( bouche )daÌnpeÌ€re.daÌnpÉ›Ì€ri.
danpÉ›ru,daÌnpÉ›Ì€ru( bouche )daÌnpeÌ€re.daÌnpÉ›Ì€ri.
danpÃ¨ru,daÌnpÉ›Ì€ru( bouche )daÌnpeÌ€re.daÌnpÉ›Ì€ri.
daÌ€nsagon,daÌ€nsagon( limite sauter.par.dessus )
dansagon,daÌ€nsagon( limite sauter.par.dessus )
daÌ€nsaÌ€gon,daÌ€nsaÌ€gon( limite sauter.par.dessus )vi.
daÌ€nsagonwale,daÌ€nsagonwale( transgression [ limite sauter.par.dessus ] acte )
dansagonwale,daÌ€nsagonwale( transgression [ limite sauter.par.dessus ] acte )
daÌnseÌ€,daÌnseÌ€â†’ÌŒ
danse,daÌnseÌ€â†’ÌŒ
dansÉ›nÉ›,DansÉ›nÉ›â†’ÌŒDaÌ€nsÉ›Ìni.DaÌ€nseÌni;DasÉ›nÉ›.
dansÃ¨nÃ¨,DansÉ›nÉ›â†’ÌŒDaÌ€nsÉ›Ìni.DaÌ€nseÌni;DasÉ›nÉ›.
daÌ€nseÌni,DaÌ€nseÌniâ†’ÌŒDaÌ€nsÉ›Ìni.DansÉ›nÉ›;DasÉ›nÉ›.
danseni,DaÌ€nseÌniâ†’ÌŒDaÌ€nsÉ›Ìni.DansÉ›nÉ›;DasÉ›nÉ›.
daÌ€nsÉ›Ìni,DaÌ€nsÉ›Ìniâ†’ÌŒDansÉ›nÉ›;DaÌ€nseÌni;DasÉ›nÉ›.
dansÉ›ni,DaÌ€nsÉ›Ìniâ†’ÌŒDansÉ›nÉ›;DaÌ€nseÌni;DasÉ›nÉ›.
dansÃ¨ni,DaÌ€nsÉ›Ìniâ†’ÌŒDansÉ›nÉ›;DaÌ€nseÌni;DasÉ›nÉ›.
daÌ€nsigi,daÌ€nsigi( limite asseoir )
dansigi,daÌ€nsigi( limite asseoir )
daÌ€nsiÌ€gi,daÌ€nsiÌ€gi( limite asseoir )
dansira,Dansiraâ†’ÌŒ(utilisÃ© pour les femmes Tarawele.)
dansogo,Dansogoâ†’ÌŒKeyita.Voir entrÃ©e principale :Dansoko.Dansoko;Donsogo.(AncÃªtre - Jatra Dansongo.)
dansoko,Dansokoâ†’ÌŒKeyita.Dansogo;Donsogo.(AncÃªtre - Jatra Dansongo.)
daÌ€nsuÌba,DaÌ€nsuÌbaâ†’ÌŒ
dansuba,DaÌ€nsuÌbaâ†’ÌŒ
daÌntan,daÌntan( bouche *privatif )
dantan,daÌntan( bouche *privatif )
daÌntanfÉ›n,daÌntanfÉ›n( muet [ bouche *privatif ] chose )
dantanfÉ›n,daÌntanfÉ›n( muet [ bouche *privatif ] chose )
dantanfÃ¨n,daÌntanfÉ›n( muet [ bouche *privatif ] chose )
daÌntanya,daÌntanya( muet [ bouche *privatif ] *abstractif )
dantanya,daÌntanya( muet [ bouche *privatif ] *abstractif )
dante,Danteâ†’ÌŒDantÉ›.
dantÉ›,DantÉ›â†’ÌŒVoir entrÃ©e principale :Dante.
dantÃ¨,DantÉ›â†’ÌŒVoir entrÃ©e principale :Dante.
daÌ€ntÉ›mÉ›,daÌ€ntÉ›mÉ›( limite passer )
dantÉ›mÉ›,daÌ€ntÉ›mÉ›( limite passer )
dantÃ¨mÃ¨,daÌ€ntÉ›mÉ›( limite passer )
daÌ€ntÉ›Ì€mÉ›,daÌ€ntÉ›Ì€mÉ›( limite passer )vi.
daÌ€ntigÉ›,daÌ€ntigÉ›( limite couper )
dantigÉ›,daÌ€ntigÉ›( limite couper )
dantigÃ¨,daÌ€ntigÉ›( limite couper )
daÌ€ntiÌ€gÉ›,daÌ€ntiÌ€gÉ›( limite couper )vr.
daÌ€ntigÉ›li,daÌ€ntigÉ›li( s'expliquer [ limite couper ] *nom d'action )
dantigÉ›li,daÌ€ntigÉ›li( s'expliquer [ limite couper ] *nom d'action )
dantigÃ¨li,daÌ€ntigÉ›li( s'expliquer [ limite couper ] *nom d'action )
daÌ€ntÉ”,daÌ€ntÉ”( limite *statif )
dantÉ”,daÌ€ntÉ”( limite *statif )
dantÃ²,daÌ€ntÉ”( limite *statif )
daÌnye,daÌnye( crÃ©er *je *postposition polysÃ©mique )
danye,daÌnye( crÃ©er *je *postposition polysÃ©mique )
daÌnyÉ›Ì€rÉ›la,daÌnyÉ›Ì€rÉ›la( poser *je mÃªme Ã  )
danyÉ›rÉ›la,daÌnyÉ›Ì€rÉ›la( poser *je mÃªme Ã  )
danyÃ¨rÃ¨la,daÌnyÉ›Ì€rÉ›la( poser *je mÃªme Ã  )
daÌnyoÌ€,DaÌnyoÌ€â†’ÌŒ
danyo,DaÌnyoÌ€â†’ÌŒ
daÌ€omÉ›,DaÌ€omÉ›â†’ÌŒ
daomÉ›,DaÌ€omÉ›â†’ÌŒ
daomÃ¨,DaÌ€omÉ›â†’ÌŒ
dapÉ›li,dapÉ›liâ†’ÌŒ
dapÃ¨li,dapÉ›liâ†’ÌŒ
dapisÉ”ni,dapisÉ”niâ†’ÌŒâ†’ 6
dapisÃ²ni,dapisÉ”niâ†’ÌŒâ†’ 6
dara,Daraâ†’ÌŒ
daÌra,DaÌraâ†’ÌŒDaramani.Daraman.
dara,DaÌraâ†’ÌŒDaramani.Daraman.
daÌ€ra,daÌ€raâ†’ÌŒâ†’ 1draÌ€.Source :fr : mettre dans de beaux draps ?
darafuri,Darafuriâ†’ÌŒ
daragi,daragiâ†’ÌŒ
daÌraja,"daÌrajaâ†’ÌŒâ†’ 15Source :ar: daraga : degrÃ©, grade ?)"
daraja,"daÌrajaâ†’ÌŒâ†’ 15Source :ar: daraga : degrÃ©, grade ?)"
daÌrajama,daÌrajama( cÃ©lÃ©britÃ© *comme de )
darajama,daÌrajama( cÃ©lÃ©britÃ© *comme de )
daÌ€raka,daÌ€rakaâ†’ÌŒâ†’ 77
daraka,daÌ€rakaâ†’ÌŒâ†’ 77
daÌ€rakase,daÌ€rakaseâ†’ÌŒ
darakase,daÌ€rakaseâ†’ÌŒ
daraki,Darakiâ†’ÌŒ
daÌrali,daÌraliâ†’ÌŒdraÌli.
darali,daÌraliâ†’ÌŒdraÌli.
daraman,Daramanâ†’ÌŒDaramani.DaÌra.
daramani,Daramaniâ†’ÌŒDaraman;DaÌra.
daramÉ›,DaramÉ›â†’ÌŒ
daramÃ¨,DaramÉ›â†’ÌŒ
daramera,Darameraâ†’ÌŒDramera.(Bergers.)
daramerra,Daramerraâ†’ÌŒVoir :Dramera.
daÌ€rapo,daÌ€rapoâ†’ÌŒâ†’ 10
darapo,daÌ€rapoâ†’ÌŒâ†’ 10
darasalamu,Darasalamuâ†’ÌŒDarisalamu.Daaru Salaami.
darawe,Daraweâ†’ÌŒ
darisalamu,Darisalamuâ†’ÌŒDaaru Salaami;Darasalamu.
dariwini,Dariwiniâ†’ÌŒ
darizan,darizanâ†’ÌŒâ†’ 7Voir entrÃ©e principale :arizan.
daÌrÉ”,daÌrÉ”( bouche dans )Voir entrÃ©e principale :daÌla.
darÉ”,daÌrÉ”( bouche dans )Voir entrÃ©e principale :daÌla.
darÃ²,daÌrÉ”( bouche dans )Voir entrÃ©e principale :daÌla.
daÌ€ro,daÌ€roâ†’ÌŒâ†’ 7
daro,daÌ€roâ†’ÌŒâ†’ 7
daÌrÉ”da,daÌrÉ”da( bouche dans poser )vr.
darÉ”da,daÌrÉ”da( bouche dans poser )vr.
darÃ²da,daÌrÉ”da( bouche dans poser )vr.
daÌrÉ”dun,daÌrÉ”dun( bouche dans manger )vr.
darÉ”dun,daÌrÉ”dun( bouche dans manger )vr.
darÃ²dun,daÌrÉ”dun( bouche dans manger )vr.
daÌrÉ”gÉ›lÉ›n,daÌrÉ”gÉ›lÉ›n( bouche.active [ bouche dans ] difficile )daÌlagÉ›lÉ›n.daÌmagÉ›lÉ›n.
darÉ”gÉ›lÉ›n,daÌrÉ”gÉ›lÉ›n( bouche.active [ bouche dans ] difficile )daÌlagÉ›lÉ›n.daÌmagÉ›lÉ›n.
darÃ²gÃ¨lÃ¨n,daÌrÉ”gÉ›lÉ›n( bouche.active [ bouche dans ] difficile )daÌlagÉ›lÉ›n.daÌmagÉ›lÉ›n.
daÌrÉ”gÉ›Ì€lÉ›ya,daÌrÉ”gÉ›Ì€lÉ›ya( bouche dans durcir [ dur *en verbe dynamique ] )vr.
darÉ”gÉ›lÉ›ya,daÌrÉ”gÉ›Ì€lÉ›ya( bouche dans durcir [ dur *en verbe dynamique ] )vr.
darÃ²gÃ¨lÃ¨ya,daÌrÉ”gÉ›Ì€lÉ›ya( bouche dans durcir [ dur *en verbe dynamique ] )vr.
daÌrÉ”kaÌ€,daÌrÉ”kaÌ€( bouche ouvrir )vt.daÌlakaÌ€.daÌrÉ”kaÌ€.
darÉ”ka,daÌrÉ”kaÌ€( bouche ouvrir )vt.daÌlakaÌ€.daÌrÉ”kaÌ€.
darÃ²ka,daÌrÉ”kaÌ€( bouche ouvrir )vt.daÌlakaÌ€.daÌrÉ”kaÌ€.
daÌrÉ”kan,daÌrÉ”kan( bouche dans cou )Voir entrÃ©e principale :daÌlakan.
darÉ”kan,daÌrÉ”kan( bouche dans cou )Voir entrÃ©e principale :daÌlakan.
darÃ²kan,daÌrÉ”kan( bouche dans cou )Voir entrÃ©e principale :daÌlakan.
daÌrÉ”kango,daÌrÉ”kango( voeu [ bouche dans cou ] dÃ©sagrÃ©able )Voir entrÃ©e principale :daÌlakango.
darÉ”kango,daÌrÉ”kango( voeu [ bouche dans cou ] dÃ©sagrÃ©able )Voir entrÃ©e principale :daÌlakango.
darÃ²kango,daÌrÉ”kango( voeu [ bouche dans cou ] dÃ©sagrÃ©able )Voir entrÃ©e principale :daÌlakango.
daÌrÉ”ko,daÌrÉ”ko( bouche Ã  affaire )daÌlako.daÌrÉ”ko.
darÉ”ko,daÌrÉ”ko( bouche Ã  affaire )daÌlako.daÌrÉ”ko.
darÃ²ko,daÌrÉ”ko( bouche Ã  affaire )daÌlako.daÌrÉ”ko.
daÌrÉ”mugan,daÌrÉ”mugan( bouche dans sucer )vr.
darÉ”mugan,daÌrÉ”mugan( bouche dans sucer )vr.
darÃ²mugan,daÌrÉ”mugan( bouche dans sucer )vr.
daÌrÉ”ndi,daÌrÉ”ndi( bouche.active [ bouche dans ] agrÃ©able )daÌlandi.daÌmandi.
darÉ”ndi,daÌrÉ”ndi( bouche.active [ bouche dans ] agrÃ©able )daÌlandi.daÌmandi.
darÃ²ndi,daÌrÉ”ndi( bouche.active [ bouche dans ] agrÃ©able )daÌlandi.daÌmandi.
daÌrÉ”nkolon,daÌrÉ”nkolon( bouche vide [ *causatif vide ] )daÌlankolon.daÌrÉ”nkolon.
darÉ”nkolon,daÌrÉ”nkolon( bouche vide [ *causatif vide ] )daÌlankolon.daÌrÉ”nkolon.
darÃ²nkolon,daÌrÉ”nkolon( bouche vide [ *causatif vide ] )daÌlankolon.daÌrÉ”nkolon.
daÌrÉ”saÌ€,daÌrÉ”saÌ€( bouche faire.mourir [ *causatif mourir ] )vt.daÌlasaÌ€.daÌrÉ”saÌ€.
darÉ”sa,daÌrÉ”saÌ€( bouche faire.mourir [ *causatif mourir ] )vt.daÌlasaÌ€.daÌrÉ”saÌ€.
darÃ²sa,daÌrÉ”saÌ€( bouche faire.mourir [ *causatif mourir ] )vt.daÌlasaÌ€.daÌrÉ”saÌ€.
daÌrÉ”saÌ€ma,daÌrÉ”saÌ€ma( bouche dans tirer.vers.soi )vt.
darÉ”sama,daÌrÉ”saÌ€ma( bouche dans tirer.vers.soi )vt.
darÃ²sama,daÌrÉ”saÌ€ma( bouche dans tirer.vers.soi )vt.
daÌrÉ”tÉ”mÉ”,daÌrÉ”tÉ”mÉ”( bouche dans ramasser )
darÉ”tÉ”mÉ”,daÌrÉ”tÉ”mÉ”( bouche dans ramasser )
darÃ²tÃ²mÃ²,daÌrÉ”tÉ”mÉ”( bouche dans ramasser )
daÌrsaÌ€laÌm,DaÌrsaÌ€laÌmâ†’ÌŒ
darsalam,DaÌrsaÌ€laÌmâ†’ÌŒ
daÌsaÌ€ma,daÌsaÌ€ma( bouche tirer.vers.soi )vt.
dasama,daÌsaÌ€ma( bouche tirer.vers.soi )vt.
daÌsan,daÌsanâ†’ÌŒdoÌsiyÉ›n.daÌsan;doÌsyan.
dasan,daÌsanâ†’ÌŒdoÌsiyÉ›n.daÌsan;doÌsyan.
daÌsanfÉ›la,daÌsanfÉ›la( bouche le.haut [ par-dessus [ ciel par ] *nom de lieu ] )
dasanfÉ›la,daÌsanfÉ›la( bouche le.haut [ par-dessus [ ciel par ] *nom de lieu ] )
dasanfÃ¨la,daÌsanfÉ›la( bouche le.haut [ par-dessus [ ciel par ] *nom de lieu ] )
daÌsaran,daÌsaran( bouche faufiler )vt.
dasaran,daÌsaran( bouche faufiler )vt.
dasÉ›nÉ›,DasÉ›nÉ›â†’ÌŒDaÌ€nsÉ›Ìni.DansÉ›nÉ›;DaÌ€nseÌni.
dasÃ¨nÃ¨,DasÉ›nÉ›â†’ÌŒDaÌ€nsÉ›Ìni.DansÉ›nÉ›;DaÌ€nseÌni.
daÌsi,daÌsi( bouche poil )
dasi,daÌsi( bouche poil )
daÌ€si,daÌ€siâ†’ÌŒâ†’ 13â†’n : 1dÉ›Ì€si.
daÌsigibali,daÌsigibali( bouche asseoir PTCP.NEG )
dasigibali,daÌsigibali( bouche asseoir PTCP.NEG )
daÌsigisigi,daÌsigisigi( bouche bÃ©gayer )vi.
dasigisigi,daÌsigisigi( bouche bÃ©gayer )vi.
daÌsiri,daÌsiri( bouche lier )
dasiri,daÌsiri( bouche lier )
daÌsiÌ€ri,daÌsiÌ€ri( bouche lier )vt.
dasizi,dasiziâ†’ÌŒ
daÌsÉ”Ì€gÉ”,daÌsÉ”Ì€gÉ”( bouche percer )vt.daÌswaÌ€.
dasÉ”gÉ”,daÌsÉ”Ì€gÉ”( bouche percer )vt.daÌswaÌ€.
dasÃ²gÃ²,daÌsÉ”Ì€gÉ”( bouche percer )vt.daÌswaÌ€.
daÌsoÌ€nya,daÌsoÌ€nya( bouche dÃ©rober [ voleur *abstractif ] )vt.Voir entrÃ©e principale :daÌsoÌ€nyÉ›.
dasonya,daÌsoÌ€nya( bouche dÃ©rober [ voleur *abstractif ] )vt.Voir entrÃ©e principale :daÌsoÌ€nyÉ›.
daÌsoÌ€nyÉ›,daÌsoÌ€nyÉ›( bouche dÃ©rober [ voleur *abstractif ] )vt.daÌsoÌ€nya.
dasonyÉ›,daÌsoÌ€nyÉ›( bouche dÃ©rober [ voleur *abstractif ] )vt.daÌsoÌ€nya.
dasonyÃ¨,daÌsoÌ€nyÉ›( bouche dÃ©rober [ voleur *abstractif ] )vt.daÌsoÌ€nya.
daÌsu,daÌsu( bouche cadavre )
dasu,daÌsu( bouche cadavre )
daÌswaÌ€,daÌswaÌ€( bouche percer )vt.daÌsÉ”Ì€gÉ”.daÌswaÌ€.
daswa,daÌswaÌ€( bouche percer )vt.daÌsÉ”Ì€gÉ”.daÌswaÌ€.
daÌtaÌ€,daÌtaÌ€( bouche prendre )vt.
data,daÌtaÌ€( bouche prendre )vt.
daÌtara,daÌtara( bouche coller )vt.
datara,daÌtara( bouche coller )vt.
dati,datiâ†’ÌŒâ†’ 1
daÌtiÌ€gÉ›,daÌtiÌ€gÉ›( bouche couper )
datigÉ›,daÌtiÌ€gÉ›( bouche couper )
datigÃ¨,daÌtiÌ€gÉ›( bouche couper )
daÌtigÉ›ndala,daÌtigÉ›ndala( bouche couper *je bouche Ã  )
datigÉ›ndala,daÌtigÉ›ndala( bouche couper *je bouche Ã  )
datigÃ¨ndala,daÌtigÉ›ndala( bouche couper *je bouche Ã  )
daÌtiÉ²É›,daÌtiÉ²É›( bouche gÃ¢ter )daÌtiyÉ›n.
datiÉ²É›,daÌtiÉ²É›( bouche gÃ¢ter )daÌtiyÉ›n.
datinyÃ¨,daÌtiÉ²É›( bouche gÃ¢ter )daÌtiyÉ›n.
daÌtiyÉ›n,daÌtiyÉ›n( bouche gÃ¢ter )daÌtiÉ²É›.daÌtiyÉ›n.
datiyÉ›n,daÌtiyÉ›n( bouche gÃ¢ter )daÌtiÉ²É›.daÌtiyÉ›n.
datiyÃ¨n,daÌtiyÉ›n( bouche gÃ¢ter )daÌtiÉ²É›.daÌtiyÉ›n.
daÌtÉ”,daÌtÉ”( bouche *statif )
datÉ”,daÌtÉ”( bouche *statif )
datÃ²,daÌtÉ”( bouche *statif )
daÌ€tÉ”,daÌ€tÉ”( syphilis.endÃ©mique *statif )
daÌtoli,daÌtoli( bouche pourri )
datoli,daÌtoli( bouche pourri )
daÌ€tu,daÌ€tu( chanvre cracher )
datu,daÌ€tu( chanvre cracher )
daÌtugu,daÌtugu( bouche fermer )vt.
datugu,daÌtugu( bouche fermer )vt.
daÌtugubali,daÌtugubali( boucher [ bouche fermer ] PTCP.NEG )
datugubali,daÌtugubali( boucher [ bouche fermer ] PTCP.NEG )
daÌtugulan,daÌtugulan( boucher [ bouche fermer ] *instrumental )
datugulan,daÌtugulan( boucher [ bouche fermer ] *instrumental )
daÌtunu,daÌtunu( bouche perdre )vi.daÌtunun.daÌtunu.
datunu,daÌtunu( bouche perdre )vi.daÌtunun.daÌtunu.
daÌtunun,daÌtunun( bouche perdre )vi.daÌtunu.
datunun,daÌtunun( bouche perdre )vi.daÌtunu.
daÌuda,DaÌudaâ†’ÌŒDaÌwuda;DaÌdaÌ€.
dauda,DaÌudaâ†’ÌŒDaÌwuda;DaÌdaÌ€.
daw,Dawâ†’ÌŒNdaw;Dafe.
dawidi,Dawidiâ†’ÌŒ
dawo,Dawoâ†’ÌŒVoir entrÃ©e principale :Dawu.
daÌwolo,daÌwolo( bouche peau )
dawolo,daÌwolo( bouche peau )
daÌwoloÉ²imibana,daÌwoloÉ²imibana( lÃ¨vre [ bouche peau ] mÃ¢cher maladie )
dawoloÉ²imibana,daÌwoloÉ²imibana( lÃ¨vre [ bouche peau ] mÃ¢cher maladie )
dawolonyimibana,daÌwoloÉ²imibana( lÃ¨vre [ bouche peau ] mÃ¢cher maladie )
dawomÉ›,DawomÉ›â†’ÌŒDahomÉ›.
dawomÃ¨,DawomÉ›â†’ÌŒDahomÉ›.
daÌwÉ”É”rÉ”,daÌwÉ”É”rÉ”( jour six )
dawÉ”É”rÉ”,daÌwÉ”É”rÉ”( jour six )
dawÃ²orÃ²,daÌwÉ”É”rÉ”( jour six )
dawu,Dawuâ†’ÌŒDawo.
daÌwuda,DaÌwudaâ†’ÌŒDaÌuda.DaÌdaÌ€.
dawuda,DaÌwudaâ†’ÌŒDaÌuda.DaÌdaÌ€.
daÌwula,daÌwulaâ†’ÌŒâ†’ 39
dawula,daÌwulaâ†’ÌŒâ†’ 39
dawulabugu,Dawulabuguâ†’ÌŒ
daÌwulama,daÌwulama( charme *comme de )
dawulama,daÌwulama( charme *comme de )
daÌwulaya,daÌwulaya( charme *abstractif )vt.
dawulaya,daÌwulaya( charme *abstractif )vt.
daÌwuli,daÌwuli( bouche se.lever )vt.
dawuli,daÌwuli( bouche se.lever )vt.
daÌwusu,daÌwusu( bouche fumer )vr.
dawusu,daÌwusu( bouche fumer )vr.
daÌwusulan,daÌwusulan( bouche Ã©carquiller *instrumental )
dawusulan,daÌwusulan( bouche Ã©carquiller *instrumental )
daÌyayaya,daÌyayaya( bouche verbiage )
dayayaya,daÌyayaya( bouche verbiage )
daÌyÉ›lÉ›,daÌyÉ›lÉ›( bouche ouvrir )
dayÉ›lÉ›,daÌyÉ›lÉ›( bouche ouvrir )
dayÃ¨lÃ¨,daÌyÉ›lÉ›( bouche ouvrir )
daÌyÉ›Ì€lÉ›,daÌyÉ›Ì€lÉ›( bouche ouvrir )vt.daÌyÉ›Ì€lÉ›n.
daÌyÉ›lÉ›lan,daÌyÉ›lÉ›lan( ouvrir [ bouche ouvrir ] *instrumental )
dayÉ›lÉ›lan,daÌyÉ›lÉ›lan( ouvrir [ bouche ouvrir ] *instrumental )
dayÃ¨lÃ¨lan,daÌyÉ›lÉ›lan( ouvrir [ bouche ouvrir ] *instrumental )
daÌyÉ›Ì€lÉ›n,daÌyÉ›Ì€lÉ›n( bouche ouvrir )vt.daÌyÉ›Ì€lÉ›.daÌyÉ›Ì€lÉ›n.
dayÉ›lÉ›n,daÌyÉ›Ì€lÉ›n( bouche ouvrir )vt.daÌyÉ›Ì€lÉ›.daÌyÉ›Ì€lÉ›n.
dayÃ¨lÃ¨n,daÌyÉ›Ì€lÉ›n( bouche ouvrir )vt.daÌyÉ›Ì€lÉ›.daÌyÉ›Ì€lÉ›n.
daÌ€yifu,daÌ€yifuâ†’ÌŒSource :Ar.
dayifu,daÌ€yifuâ†’ÌŒSource :Ar.
daÌyiÌ€ra,daÌyiÌ€ra( bouche montrer )daÌjiÌ€ra.daÌyiÌ€ra.
dayira,daÌyiÌ€ra( bouche montrer )daÌjiÌ€ra.daÌyiÌ€ra.
daÌyiÌ€rimÉ›,daÌyiÌ€rimÉ›â†’ÌŒdaÌhiÌ€rimÉ›.daÌyiÌ€rimÉ›.Ar. dara:him 'drachmes'
dayirimÉ›,daÌyiÌ€rimÉ›â†’ÌŒdaÌhiÌ€rimÉ›.daÌyiÌ€rimÉ›.Ar. dara:him 'drachmes'
dayirimÃ¨,daÌyiÌ€rimÉ›â†’ÌŒdaÌhiÌ€rimÉ›.daÌyiÌ€rimÉ›.Ar. dara:him 'drachmes'
deÌ€,deÌ€â†’ÌŒâ†’ 10535
de,deÌ€â†’ÌŒâ†’ 10535
dÉ›Ì,dÉ›Ìâ†’ÌŒâ†’ 1565
dÉ›,dÉ›Ìâ†’ÌŒâ†’ 1565
dÃ¨,dÉ›Ìâ†’ÌŒâ†’ 1565
dÉ›ÌbÉ›,dÉ›ÌbÉ›â†’ÌŒâ†’ 8
dÉ›bÉ›,dÉ›ÌbÉ›â†’ÌŒâ†’ 8
dÃ¨bÃ¨,dÉ›ÌbÉ›â†’ÌŒâ†’ 8
dÉ›Ì€bÉ›,dÉ›Ì€bÉ›â†’ÌŒâ†’ 56
dÉ›ÌbÉ›dÉ›bÉ›,dÉ›ÌbÉ›dÉ›bÉ›â†’ÌŒâ†’ 1
dÉ›bÉ›dÉ›bÉ›,dÉ›ÌbÉ›dÉ›bÉ›â†’ÌŒâ†’ 1
dÃ¨bÃ¨dÃ¨bÃ¨,dÉ›ÌbÉ›dÉ›bÉ›â†’ÌŒâ†’ 1
dÉ›bÉ›dÉ›bÉ›nin,dÉ›bÉ›dÉ›bÉ›ninâ†’ÌŒ
dÃ¨bÃ¨dÃ¨bÃ¨nin,dÉ›bÉ›dÉ›bÉ›ninâ†’ÌŒ
dÉ›Ì€bÉ›li,dÉ›Ì€bÉ›liâ†’ÌŒdaÌ€bali.daÌ€bari;dÉ›Ì€bÉ›li.
dÉ›bÉ›li,dÉ›Ì€bÉ›liâ†’ÌŒdaÌ€bali.daÌ€bari;dÉ›Ì€bÉ›li.
dÃ¨bÃ¨li,dÉ›Ì€bÉ›liâ†’ÌŒdaÌ€bali.daÌ€bari;dÉ›Ì€bÉ›li.
dÉ›ÌbÉ›n,dÉ›ÌbÉ›nâ†’ÌŒ
dÉ›bÉ›n,dÉ›ÌbÉ›nâ†’ÌŒ
dÃ¨bÃ¨n,dÉ›ÌbÉ›nâ†’ÌŒ
dÉ›Ì€bÉ›n,dÉ›Ì€bÉ›nâ†’ÌŒâ†’ 43
debi,Debiâ†’ÌŒ
dÉ›Ì€bi,dÉ›Ì€biâ†’ÌŒdaÌ€bi.dÉ›Ì€bi.
dÉ›bi,dÉ›Ì€biâ†’ÌŒdaÌ€bi.dÉ›Ì€bi.
dÃ¨bi,dÉ›Ì€biâ†’ÌŒdaÌ€bi.dÉ›Ì€bi.
debo,Deboâ†’ÌŒ
deÌ€degeru,deÌ€degeruâ†’ÌŒ
dedegeru,deÌ€degeruâ†’ÌŒ
deÌdenin,deÌdenin( *diminutif )
dedenin,deÌdenin( *diminutif )
dÉ›Ì€É›mÉ›dÉ›É›mÉ›,dÉ›Ì€É›mÉ›dÉ›É›mÉ›â†’ÌŒdÉ›Ì€mÉ›dÉ›mÉ›.
dÉ›É›mÉ›dÉ›É›mÉ›,dÉ›Ì€É›mÉ›dÉ›É›mÉ›â†’ÌŒdÉ›Ì€mÉ›dÉ›mÉ›.
dÃ¨emÃ¨dÃ¨emÃ¨,dÉ›Ì€É›mÉ›dÉ›É›mÉ›â†’ÌŒdÉ›Ì€mÉ›dÉ›mÉ›.
dÉ›Ì€É›mu,dÉ›Ì€É›muâ†’ÌŒvi.jÉ›Ì€mu.jÉ›Ì€É›mu;dÉ›Ì€É›mu;dÉ›Ì€gÉ›mu.
dÉ›É›mu,dÉ›Ì€É›muâ†’ÌŒvi.jÉ›Ì€mu.jÉ›Ì€É›mu;dÉ›Ì€É›mu;dÉ›Ì€gÉ›mu.
dÃ¨emu,dÉ›Ì€É›muâ†’ÌŒvi.jÉ›Ì€mu.jÉ›Ì€É›mu;dÉ›Ì€É›mu;dÉ›Ì€gÉ›mu.
dÉ›Ì€É›mukan,dÉ›Ì€É›mukan( parole cou )jÉ›Ì€mukan.jÉ›Ì€É›mukan;dÉ›Ì€É›mukan;dÉ›Ì€gÉ›mukan.
dÉ›É›mukan,dÉ›Ì€É›mukan( parole cou )jÉ›Ì€mukan.jÉ›Ì€É›mukan;dÉ›Ì€É›mukan;dÉ›Ì€gÉ›mukan.
dÃ¨emukan,dÉ›Ì€É›mukan( parole cou )jÉ›Ì€mukan.jÉ›Ì€É›mukan;dÉ›Ì€É›mukan;dÉ›Ì€gÉ›mukan.
dÉ›ÌÉ›ndÉ›,dÉ›ÌÉ›ndÉ›â†’ÌŒ
dÉ›É›ndÉ›,dÉ›ÌÉ›ndÉ›â†’ÌŒ
dÃ¨endÃ¨,dÉ›ÌÉ›ndÉ›â†’ÌŒ
dÉ›Ì€É›ndÉ›,dÉ›Ì€É›ndÉ›â†’ÌŒdÉ›Ì€ndÉ›.dÉ›Ì€ndÉ›n;dÉ›Ì€É›ndÉ›É›n;dÉ›Ì€É›ndÉ›;daÌ€nda.
dÉ›Ì€É›ndÉ›É›n,dÉ›Ì€É›ndÉ›É›nâ†’ÌŒdÉ›Ì€ndÉ›.dÉ›Ì€ndÉ›n;dÉ›Ì€É›ndÉ›É›n;dÉ›Ì€É›ndÉ›;daÌ€nda.
dÉ›É›ndÉ›É›n,dÉ›Ì€É›ndÉ›É›nâ†’ÌŒdÉ›Ì€ndÉ›.dÉ›Ì€ndÉ›n;dÉ›Ì€É›ndÉ›É›n;dÉ›Ì€É›ndÉ›;daÌ€nda.
dÃ¨endÃ¨en,dÉ›Ì€É›ndÉ›É›nâ†’ÌŒdÉ›Ì€ndÉ›.dÉ›Ì€ndÉ›n;dÉ›Ì€É›ndÉ›É›n;dÉ›Ì€É›ndÉ›;daÌ€nda.
deÌ€enkun,deÌ€enkunâ†’ÌŒâ†’ 2deÌ€nkun.deÌ€ngu;dÉ›Ì€É›nkun;deÌ€enkun;jeÌ€enkun;jeÌ€ngu;jeÌ€nku.
deenkun,deÌ€enkunâ†’ÌŒâ†’ 2deÌ€nkun.deÌ€ngu;dÉ›Ì€É›nkun;deÌ€enkun;jeÌ€enkun;jeÌ€ngu;jeÌ€nku.
dÉ›ÌÉ›nkun,dÉ›ÌÉ›nkunâ†’ÌŒvt.
dÉ›É›nkun,dÉ›ÌÉ›nkunâ†’ÌŒvt.
dÃ¨enkun,dÉ›ÌÉ›nkunâ†’ÌŒvt.
dÉ›Ì€É›nkun,dÉ›Ì€É›nkunâ†’ÌŒdeÌ€nkun.deÌ€ngu;dÉ›Ì€É›nkun;deÌ€enkun;jeÌ€enkun;jeÌ€ngu;jeÌ€nku.
dÉ›É›rudÉ›É›ru,dÉ›É›rudÉ›É›ruâ†’ÌŒ
dÃ¨erudÃ¨eru,dÉ›É›rudÉ›É›ruâ†’ÌŒ
def,DEFâ†’ÌŒVoir entrÃ©e principale :deÌ€yÉ›fu.
dÉ›ÌfÉ›,dÉ›ÌfÉ›â†’ÌŒâ†’ 1vt.
dÉ›fÉ›,dÉ›ÌfÉ›â†’ÌŒâ†’ 1vt.
dÃ¨fÃ¨,dÉ›ÌfÉ›â†’ÌŒâ†’ 1vt.
deferÉ”kizamini,deferÉ”kizaminiâ†’ÌŒâ†’n.prop : 3
deferÃ²kizamini,deferÉ”kizaminiâ†’ÌŒâ†’n.prop : 3
deÌfile,deÌfileâ†’ÌŒ
defile,deÌfileâ†’ÌŒ
dÉ›Ì€fu,dÉ›Ì€fuâ†’ÌŒdeÌ€yÉ›fu.Fr. DEF
dÉ›fu,dÉ›Ì€fuâ†’ÌŒdeÌ€yÉ›fu.Fr. DEF
dÃ¨fu,dÉ›Ì€fuâ†’ÌŒdeÌ€yÉ›fu.Fr. DEF
deÌ€ge,deÌ€geâ†’ÌŒâ†’ 173
dege,deÌ€geâ†’ÌŒâ†’ 173
dÉ›Ì€gÉ›,dÉ›Ì€gÉ›â†’ÌŒâ†’ 97
dÉ›gÉ›,dÉ›Ì€gÉ›â†’ÌŒâ†’ 97
dÃ¨gÃ¨,dÉ›Ì€gÉ›â†’ÌŒâ†’ 97
deÌ€gebaa,deÌ€gebaa( enseigner *agent occasionnel )
degebaa,deÌ€gebaa( enseigner *agent occasionnel )
deÌ€gedege,deÌ€gedegeâ†’ÌŒvt.lÃ¨gelege;deÌ€gedegelima.
degedege,deÌ€gedegeâ†’ÌŒvt.lÃ¨gelege;deÌ€gedegelima.
dÉ›Ì€gÉ›dÉ›gÉ›,dÉ›Ì€gÉ›dÉ›gÉ›â†’ÌŒvt.
dÉ›gÉ›dÉ›gÉ›,dÉ›Ì€gÉ›dÉ›gÉ›â†’ÌŒvt.
dÃ¨gÃ¨dÃ¨gÃ¨,dÉ›Ì€gÉ›dÉ›gÉ›â†’ÌŒvt.
deÌ€gedegeli,deÌ€gedegeliâ†’ÌŒdeÌ€ndegelu.deÌ€gedegelu;deÌ€ndegeru;deÌ€ndege.
degedegeli,deÌ€gedegeliâ†’ÌŒdeÌ€ndegelu.deÌ€gedegelu;deÌ€ndegeru;deÌ€ndege.
deÌ€gedegelima,deÌ€gedegelimaâ†’ÌŒvt.deÌ€gedege.lÃ¨gelege.
degedegelima,deÌ€gedegelimaâ†’ÌŒvt.deÌ€gedege.lÃ¨gelege.
deÌ€gedegelu,deÌ€gedegeluâ†’ÌŒdeÌ€ndegelu.deÌ€gedegeli;deÌ€ndegeru;deÌ€ndege.
degedegelu,deÌ€gedegeluâ†’ÌŒdeÌ€ndegelu.deÌ€gedegeli;deÌ€ndegeru;deÌ€ndege.
deÌ€gedegeluma,deÌ€gedegelumaâ†’ÌŒ
degedegeluma,deÌ€gedegelumaâ†’ÌŒ
deÌ€geden,deÌ€geden( enseigner enfant )
degeden,deÌ€geden( enseigner enfant )
deÌ€geli,deÌ€geli( enseigner *nom d'action )
degeli,deÌ€geli( enseigner *nom d'action )
deÌ€gelibaa,deÌ€gelibaa( enseigner *nom d'action *agent occasionnel )Voir entrÃ©e principale :deÌ€gelibaga.
degelibaa,deÌ€gelibaa( enseigner *nom d'action *agent occasionnel )Voir entrÃ©e principale :deÌ€gelibaga.
deÌ€gelibaga,deÌ€gelibaga( enseigner *nom d'action *agent occasionnel )deÌ€gelibaa.
degelibaga,deÌ€gelibaga( enseigner *nom d'action *agent occasionnel )deÌ€gelibaa.
deÌ€gelikaramÉ”gÉ”,deÌ€gelikaramÉ”gÉ”( apprentissage [ enseigner *nom d'action ] maÃ®tre [ homme ] )
degelikaramÉ”gÉ”,deÌ€gelikaramÉ”gÉ”( apprentissage [ enseigner *nom d'action ] maÃ®tre [ homme ] )
degelikaramÃ²gÃ²,deÌ€gelikaramÉ”gÉ”( apprentissage [ enseigner *nom d'action ] maÃ®tre [ homme ] )
dÉ›Ì€gÉ›mu,dÉ›Ì€gÉ›muâ†’ÌŒvi.jÉ›Ì€mu.jÉ›Ì€É›mu;dÉ›Ì€É›mu;dÉ›Ì€gÉ›mu.
dÉ›gÉ›mu,dÉ›Ì€gÉ›muâ†’ÌŒvi.jÉ›Ì€mu.jÉ›Ì€É›mu;dÉ›Ì€É›mu;dÉ›Ì€gÉ›mu.
dÃ¨gÃ¨mu,dÉ›Ì€gÉ›muâ†’ÌŒvi.jÉ›Ì€mu.jÉ›Ì€É›mu;dÉ›Ì€É›mu;dÉ›Ì€gÉ›mu.
dÉ›Ì€gÉ›mukan,dÉ›Ì€gÉ›mukan( parole cou )jÉ›Ì€mukan.jÉ›Ì€É›mukan;dÉ›Ì€É›mukan;dÉ›Ì€gÉ›mukan.
dÉ›gÉ›mukan,dÉ›Ì€gÉ›mukan( parole cou )jÉ›Ì€mukan.jÉ›Ì€É›mukan;dÉ›Ì€É›mukan;dÉ›Ì€gÉ›mukan.
dÃ¨gÃ¨mukan,dÉ›Ì€gÉ›mukan( parole cou )jÉ›Ì€mukan.jÉ›Ì€É›mukan;dÉ›Ì€É›mukan;dÉ›Ì€gÉ›mukan.
dÉ›ÌgÉ›n,dÉ›ÌgÉ›nâ†’ÌŒvt.
dÉ›gÉ›n,dÉ›ÌgÉ›nâ†’ÌŒvt.
dÃ¨gÃ¨n,dÉ›ÌgÉ›nâ†’ÌŒvt.
degÉ›nbere,DegÉ›nbereâ†’ÌŒ
degÃ¨nbere,DegÉ›nbereâ†’ÌŒ
deÌgere,deÌgereâ†’ÌŒâ†’ 44deÌgre.
degere,deÌgereâ†’ÌŒâ†’ 44deÌgre.
deÌgeresumanan,deÌgeresumanan( degrÃ© mesurer *instrumental )deÌgresumanan.fr : degrÃ©
degeresumanan,deÌgeresumanan( degrÃ© mesurer *instrumental )deÌgresumanan.fr : degrÃ©
deÌgre,deÌgreâ†’ÌŒdeÌgere.deÌgre.
degre,deÌgreâ†’ÌŒdeÌgere.deÌgre.
deÌgresumanan,deÌgresumanan( degrÃ© mesurer *instrumental )deÌgeresumanan.deÌgresumanan.fr : degrÃ©
degresumanan,deÌgresumanan( degrÃ© mesurer *instrumental )deÌgeresumanan.deÌgresumanan.fr : degrÃ©
deÌ€gun,deÌ€gunâ†’ÌŒâ†’ 61vt.
degun,deÌ€gunâ†’ÌŒâ†’ 61vt.
dekamÉ›tÉ›rÉ›,dekamÉ›tÉ›rÉ›â†’ÌŒâ†’ 2
dekamÃ¨tÃ¨rÃ¨,dekamÉ›tÉ›rÉ›â†’ÌŒâ†’ 2
dekere,dekereâ†’ÌŒ
dekilarasÉ”n,dekilarasÉ”nâ†’ÌŒ
dekilarasÃ²n,dekilarasÉ”nâ†’ÌŒ
dekiliki,dekilikiâ†’ÌŒ
dÉ›kisitorosi,dÉ›kisitorosiâ†’ÌŒâ†’n.prop : 1
dÃ¨kisitorosi,dÉ›kisitorosiâ†’ÌŒâ†’n.prop : 1
dÉ›kisitorÉ”si,dÉ›kisitorÉ”siâ†’ÌŒVoir entrÃ©e principale :dÉ›kisitorosi.
dÃ¨kisitorÃ²si,dÉ›kisitorÉ”siâ†’ÌŒVoir entrÃ©e principale :dÉ›kisitorosi.
dÉ›kizametazÉ”ni,dÉ›kizametazÉ”niâ†’ÌŒâ†’ 1
dÃ¨kizametazÃ²ni,dÉ›kizametazÉ”niâ†’ÌŒâ†’ 1
dekodÉ›ri,dekodÉ›riâ†’ÌŒâ†’ 3
dekodÃ¨ri,dekodÉ›riâ†’ÌŒâ†’ 3
dÉ›ÌlÉ›,dÉ›ÌlÉ›â†’ÌŒvt.
dÉ›lÉ›,dÉ›ÌlÉ›â†’ÌŒvt.
dÃ¨lÃ¨,dÉ›ÌlÉ›â†’ÌŒvt.
dÉ›ÌlÉ›dÉ›lÉ›dÉ›lÉ›,dÉ›ÌlÉ›dÉ›lÉ›dÉ›lÉ›â†’ÌŒdlÉ›ÌdlÉ›dlÉ›.
dÉ›lÉ›dÉ›lÉ›dÉ›lÉ›,dÉ›ÌlÉ›dÉ›lÉ›dÉ›lÉ›â†’ÌŒdlÉ›ÌdlÉ›dlÉ›.
dÃ¨lÃ¨dÃ¨lÃ¨dÃ¨lÃ¨,dÉ›ÌlÉ›dÉ›lÉ›dÉ›lÉ›â†’ÌŒdlÉ›ÌdlÉ›dlÉ›.
deÌlegasÉ”n,deÌlegasÉ”nâ†’ÌŒâ†’ 3Source :fr. dÃ©lÃ©gation.
delegasÉ”n,deÌlegasÉ”nâ†’ÌŒâ†’ 3Source :fr. dÃ©lÃ©gation.
delegasÃ²n,deÌlegasÉ”nâ†’ÌŒâ†’ 3Source :fr. dÃ©lÃ©gation.
deÌ€lege,deÌ€legeâ†’ÌŒâ†’ 7deÌlege.
delege,deÌ€legeâ†’ÌŒâ†’ 7deÌlege.
deÌli,deÌliâ†’ÌŒâ†’ 14dÉ›Ìli.
deli,deÌliâ†’ÌŒâ†’ 14dÉ›Ìli.
deÌ€li,deÌ€liâ†’ÌŒâ†’ 18dÉ›Ì€li.
dÉ›Ìli,dÉ›Ìliâ†’ÌŒdeÌli.dÉ›Ìli.
dÉ›li,dÉ›Ìliâ†’ÌŒdeÌli.dÉ›Ìli.
dÃ¨li,dÉ›Ìliâ†’ÌŒdeÌli.dÉ›Ìli.
dÉ›Ì€li,dÉ›Ì€liâ†’ÌŒdeÌ€li.dÉ›Ì€li.
deÌ€liko,deÌ€liko( habitude affaire )deÌ€limako.
deliko,deÌ€liko( habitude affaire )deÌ€limako.
deÌlilikÉ›la,deÌlilikÉ›la( prier *nom d'action faire *agent permanent )
delilikÉ›la,deÌlilikÉ›la( prier *nom d'action faire *agent permanent )
delilikÃ¨la,deÌlilikÉ›la( prier *nom d'action faire *agent permanent )
deÌ€limako,deÌ€limako( habitude *comme de affaire )Voir entrÃ©e principale :deÌ€liko.
delimako,deÌ€limako( habitude *comme de affaire )Voir entrÃ©e principale :deÌ€liko.
deÌ€lina,deÌ€lina( habitude *mental1 )
delina,deÌ€lina( habitude *mental1 )
deÌ€linanko,deÌ€linanko( habitude [ habitude *mental1 ] affaire )
delinanko,deÌ€linanko( habitude [ habitude *mental1 ] affaire )
deÌ€liÉ²É”gÉ”n,deÌ€liÉ²É”gÉ”n( avoir.l'habitude *partenaire rÃ©ciproque )
deliÉ²É”gÉ”n,deÌ€liÉ²É”gÉ”n( avoir.l'habitude *partenaire rÃ©ciproque )
delinyÃ²gÃ²n,deÌ€liÉ²É”gÉ”n( avoir.l'habitude *partenaire rÃ©ciproque )
dÉ›lita,dÉ›litaâ†’ÌŒâ†’ 3
dÃ¨lita,dÉ›litaâ†’ÌŒâ†’ 3
delÉ”si,DelÉ”siâ†’ÌŒ
delÃ²si,DelÉ”siâ†’ÌŒ
dÉ›Ì€mÉ›,dÉ›Ì€mÉ›â†’ÌŒâ†’ 498dÉ›Ì€mÉ›n.
dÉ›mÉ›,dÉ›Ì€mÉ›â†’ÌŒâ†’ 498dÉ›Ì€mÉ›n.
dÃ¨mÃ¨,dÉ›Ì€mÉ›â†’ÌŒâ†’ 498dÉ›Ì€mÉ›n.
dÉ›Ì€mÉ›baa,dÉ›Ì€mÉ›baa( aider *agent occasionnel )Voir entrÃ©e principale :dÉ›Ì€mÉ›baga.
dÉ›mÉ›baa,dÉ›Ì€mÉ›baa( aider *agent occasionnel )Voir entrÃ©e principale :dÉ›Ì€mÉ›baga.
dÃ¨mÃ¨baa,dÉ›Ì€mÉ›baa( aider *agent occasionnel )Voir entrÃ©e principale :dÉ›Ì€mÉ›baga.
dÉ›Ì€mÉ›baga,dÉ›Ì€mÉ›baga( aider *agent occasionnel )dÉ›Ì€mÉ›baa.
dÉ›mÉ›baga,dÉ›Ì€mÉ›baga( aider *agent occasionnel )dÉ›Ì€mÉ›baa.
dÃ¨mÃ¨baga,dÉ›Ì€mÉ›baga( aider *agent occasionnel )dÉ›Ì€mÉ›baa.
dÉ›Ì€mÉ›dÉ›mÉ›,dÉ›Ì€mÉ›dÉ›mÉ›â†’ÌŒâ†’ 7Voir entrÃ©e principale :dÉ›Ì€É›mÉ›dÉ›É›mÉ›.
dÉ›mÉ›dÉ›mÉ›,dÉ›Ì€mÉ›dÉ›mÉ›â†’ÌŒâ†’ 7Voir entrÃ©e principale :dÉ›Ì€É›mÉ›dÉ›É›mÉ›.
dÃ¨mÃ¨dÃ¨mÃ¨,dÉ›Ì€mÉ›dÉ›mÉ›â†’ÌŒâ†’ 7Voir entrÃ©e principale :dÉ›Ì€É›mÉ›dÉ›É›mÉ›.
dÉ›Ì€mÉ›n,dÉ›Ì€mÉ›nâ†’ÌŒâ†’ 62dÉ›Ì€mÉ›.dÉ›Ì€mÉ›n.
dÉ›mÉ›n,dÉ›Ì€mÉ›nâ†’ÌŒâ†’ 62dÉ›Ì€mÉ›.dÉ›Ì€mÉ›n.
dÃ¨mÃ¨n,dÉ›Ì€mÉ›nâ†’ÌŒâ†’ 62dÉ›Ì€mÉ›.dÉ›Ì€mÉ›n.
dÉ›Ì€mÉ›nan,dÉ›Ì€mÉ›nan( aider *instrumental )
dÉ›mÉ›nan,dÉ›Ì€mÉ›nan( aider *instrumental )
dÃ¨mÃ¨nan,dÉ›Ì€mÉ›nan( aider *instrumental )
dÉ›Ì€mÉ›É²ini,dÉ›Ì€mÉ›É²ini( aide chercher )
dÉ›mÉ›É²ini,dÉ›Ì€mÉ›É²ini( aide chercher )
dÃ¨mÃ¨nyini,dÉ›Ì€mÉ›É²ini( aide chercher )
dÉ›Ì€mÉ›É²É”gÉ”n,dÉ›Ì€mÉ›É²É”gÉ”n( aider *partenaire rÃ©ciproque )
dÉ›mÉ›É²É”gÉ”n,dÉ›Ì€mÉ›É²É”gÉ”n( aider *partenaire rÃ©ciproque )
dÃ¨mÃ¨nyÃ²gÃ²n,dÉ›Ì€mÉ›É²É”gÉ”n( aider *partenaire rÃ©ciproque )
demifinali,demifinaliâ†’ÌŒâ†’ 7demi-finali.
demi-finali,demi-finaliâ†’ÌŒdemifinali.demi-finali.
deÌmokarasi,deÌmokarasiâ†’ÌŒâ†’ 54
demokarasi,deÌmokarasiâ†’ÌŒâ†’ 54
demokarati,demokaratiâ†’ÌŒâ†’ 1
demokaratiki,demokaratikiâ†’ÌŒâ†’ 7
deÌmu,DeÌmuâ†’ÌŒ
demu,DeÌmuâ†’ÌŒ
deÌn,deÌnâ†’ÌŒâ†’ 4572
den,deÌnâ†’ÌŒâ†’ 4572
deÌ€n,deÌ€nâ†’ÌŒâ†’ 4vr.deÌ€.jeÌ€;deÌ€n.
dÉ›Ìn,dÉ›Ìnâ†’ÌŒâ†’ 7â†’v-v : 2vi.
dÉ›n,dÉ›Ìnâ†’ÌŒâ†’ 7â†’v-v : 2vi.
dÃ¨n,dÉ›Ìnâ†’ÌŒâ†’ 7â†’v-v : 2vi.
deÌ€na,DeÌ€naâ†’ÌŒDako(Agriculteurs).
dena,DeÌ€naâ†’ÌŒDako(Agriculteurs).
denba,Denbaâ†’ÌŒ(Bergers.)
deÌnba,deÌnba( enfant mÃ¨re )deÌnbaÉ²uman.
denba,deÌnba( enfant mÃ¨re )deÌnbaÉ²uman.
deÌ€nba,DeÌ€nbaâ†’ÌŒ
deÌ€nbaÌga,DeÌ€nbaÌgaâ†’ÌŒ
denbaga,DeÌ€nbaÌgaâ†’ÌŒ
deÌnbajala,deÌnbajala( mÃ¨re [ enfant mÃ¨re ] cordon )
denbajala,deÌnbajala( mÃ¨re [ enfant mÃ¨re ] cordon )
deÌnbajugu,deÌnbajugu( mÃ¨re [ enfant mÃ¨re ] mÃ©chant )
denbajugu,deÌnbajugu( mÃ¨re [ enfant mÃ¨re ] mÃ©chant )
deÌnbaÉ²uman,deÌnbaÉ²uman( enfant mÃ¨re bon [ *adjectivateur ] )Voir entrÃ©e principale :deÌnba.
denbaÉ²uman,deÌnbaÉ²uman( enfant mÃ¨re bon [ *adjectivateur ] )Voir entrÃ©e principale :deÌnba.
denbanyuman,deÌnbaÉ²uman( enfant mÃ¨re bon [ *adjectivateur ] )Voir entrÃ©e principale :deÌnba.
deÌnbatigi,deÌnbatigi( mÃ¨re [ enfant mÃ¨re ] maÃ®tre )
denbatigi,deÌnbatigi( mÃ¨re [ enfant mÃ¨re ] maÃ®tre )
deÌnbatigiya,deÌnbatigiya( mÃ¨re.de.famille [ mÃ¨re [ enfant mÃ¨re ] maÃ®tre ] *abstractif )vi.
denbatigiya,deÌnbatigiya( mÃ¨re.de.famille [ mÃ¨re [ enfant mÃ¨re ] maÃ®tre ] *abstractif )vi.
deÌnbaya,deÌnbaya( mÃ¨re [ enfant mÃ¨re ] *abstractif )vi.
denbaya,deÌnbaya( mÃ¨re [ enfant mÃ¨re ] *abstractif )vi.
deÌnbayatigi,deÌnbayatigi( famille [ mÃ¨re [ enfant mÃ¨re ] *abstractif ] maÃ®tre )
denbayatigi,deÌnbayatigi( famille [ mÃ¨re [ enfant mÃ¨re ] *abstractif ] maÃ®tre )
deÌ€nbele,DeÌ€nbeleâ†’ÌŒDaÌ€nbÉ›lÉ›;DaÌ€nbele.
denbele,DeÌ€nbeleâ†’ÌŒDaÌ€nbÉ›lÉ›;DaÌ€nbele.
deÌnbo,deÌnbo( enfant excrÃ©ment )
denbo,deÌnbo( enfant excrÃ©ment )
deÌnbolo,deÌnbolo( enfant branche )
denbolo,deÌnbolo( enfant branche )
dÉ›Ìnda,dÉ›Ìnda( Ãªtre.suspendu bouche )
dÉ›nda,dÉ›Ìnda( Ãªtre.suspendu bouche )
dÃ¨nda,dÉ›Ìnda( Ãªtre.suspendu bouche )
dende,Dendeâ†’ÌŒ
deÌ€nde,deÌ€ndeâ†’ÌŒ
dende,deÌ€ndeâ†’ÌŒ
dÉ›ndÉ›,DÉ›ndÉ›â†’ÌŒ
dÃ¨ndÃ¨,DÉ›ndÉ›â†’ÌŒ
dÉ›ÌndÉ›,dÉ›ÌndÉ›â†’ÌŒvt.
dÉ›ndÉ›,dÉ›ÌndÉ›â†’ÌŒvt.
dÉ›Ì€ndÉ›,dÉ›Ì€ndÉ›â†’ÌŒdÉ›Ì€ndÉ›n;dÉ›Ì€É›ndÉ›É›n;dÉ›Ì€É›ndÉ›;daÌ€nda.
deÌ€ndege,deÌ€ndegeâ†’ÌŒdeÌ€ndegelu.deÌ€gedegeli;deÌ€gedegelu;deÌ€ndegeru.
dendege,deÌ€ndegeâ†’ÌŒdeÌ€ndegelu.deÌ€gedegeli;deÌ€gedegelu;deÌ€ndegeru.
deÌ€ndegeli,deÌ€ndegeliâ†’ÌŒVoir entrÃ©e principale :deÌ€ndegeru.
dendegeli,deÌ€ndegeliâ†’ÌŒVoir entrÃ©e principale :deÌ€ndegeru.
deÌ€ndegelu,deÌ€ndegeluâ†’ÌŒdeÌ€gedegeli;deÌ€gedegelu;deÌ€ndegeru;deÌ€ndege.
dendegelu,deÌ€ndegeluâ†’ÌŒdeÌ€gedegeli;deÌ€gedegelu;deÌ€ndegeru;deÌ€ndege.
deÌ€ndegeru,deÌ€ndegeruâ†’ÌŒâ†’ 1deÌ€ndegelu.deÌ€gedegeli;deÌ€gedegelu;deÌ€ndege.
dendegeru,deÌ€ndegeruâ†’ÌŒâ†’ 1deÌ€ndegelu.deÌ€gedegeli;deÌ€gedegelu;deÌ€ndege.
dÉ›Ì€ndÉ›n,dÉ›Ì€ndÉ›nâ†’ÌŒdÉ›Ì€ndÉ›.dÉ›Ì€É›ndÉ›É›n;dÉ›Ì€É›ndÉ›;daÌ€nda.
dÉ›ndÉ›n,dÉ›Ì€ndÉ›nâ†’ÌŒdÉ›Ì€ndÉ›.dÉ›Ì€É›ndÉ›É›n;dÉ›Ì€É›ndÉ›;daÌ€nda.
dÃ¨ndÃ¨n,dÉ›Ì€ndÉ›nâ†’ÌŒdÉ›Ì€ndÉ›.dÉ›Ì€É›ndÉ›É›n;dÉ›Ì€É›ndÉ›;daÌ€nda.
dÉ›ÌndÉ›ndÉ›n,dÉ›ÌndÉ›ndÉ›nâ†’ÌŒâ†’ 3
dÉ›ndÉ›ndÉ›n,dÉ›ÌndÉ›ndÉ›nâ†’ÌŒâ†’ 3
dÃ¨ndÃ¨ndÃ¨n,dÉ›ÌndÉ›ndÉ›nâ†’ÌŒâ†’ 3
dÉ›Ì€nÉ›,dÉ›Ì€nÉ›â†’ÌŒdÉ›Ì€nÉ›n.dÉ›Ì€nÉ›.
dÉ›nÉ›,dÉ›Ì€nÉ›â†’ÌŒdÉ›Ì€nÉ›n.dÉ›Ì€nÉ›.
dÃ¨nÃ¨,dÉ›Ì€nÉ›â†’ÌŒdÉ›Ì€nÉ›n.dÉ›Ì€nÉ›.
dÉ›Ì€É²É›,dÉ›Ì€É²É›â†’ÌŒâ†’ 12
dÉ›É²É›,dÉ›Ì€É²É›â†’ÌŒâ†’ 12
dÃ¨nyÃ¨,dÉ›Ì€É²É›â†’ÌŒâ†’ 12
dÉ›Ì€nÉ›n,dÉ›Ì€nÉ›nâ†’ÌŒâ†’ 27dÉ›Ì€nÉ›.
dÉ›nÉ›n,dÉ›Ì€nÉ›nâ†’ÌŒâ†’ 27dÉ›Ì€nÉ›.
dÃ¨nÃ¨n,dÉ›Ì€nÉ›nâ†’ÌŒâ†’ 27dÉ›Ì€nÉ›.
dÉ›nÉ›nba,DÉ›nÉ›nbaâ†’ÌŒ
dÃ¨nÃ¨nba,DÉ›nÉ›nbaâ†’ÌŒ
deÌnfa,deÌnfa( enfant pÃ¨re )
denfa,deÌnfa( enfant pÃ¨re )
deÌnfaga,deÌnfaga( enfant tuer )
denfaga,deÌnfaga( enfant tuer )
deÌnfÉ”lÉ”ya,deÌnfÉ”lÉ”ya( enfant premier *abstractif )
denfÉ”lÉ”ya,deÌnfÉ”lÉ”ya( enfant premier *abstractif )
denfÃ²lÃ²ya,deÌnfÉ”lÉ”ya( enfant premier *abstractif )
dÉ›Ì€ngÉ›nÉ›ya,dÉ›Ì€ngÉ›nÉ›yaâ†’ÌŒâ†’ 1daÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dÉ›ngÉ›nÉ›ya,dÉ›Ì€ngÉ›nÉ›yaâ†’ÌŒâ†’ 1daÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dÃ¨ngÃ¨nÃ¨ya,dÉ›Ì€ngÉ›nÉ›yaâ†’ÌŒâ†’ 1daÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
deÌ€ngu,deÌ€nguâ†’ÌŒâ†’ 3deÌ€nkun.dÉ›Ì€É›nkun;deÌ€enkun;jeÌ€enkun;jeÌ€ngu;jeÌ€nku.
dengu,deÌ€nguâ†’ÌŒâ†’ 3deÌ€nkun.dÉ›Ì€É›nkun;deÌ€enkun;jeÌ€enkun;jeÌ€ngu;jeÌ€nku.
denisi,Denisiâ†’ÌŒ
deÌnjÉ”baliya,deÌnjÉ”baliya( enfant dresser PTCP.NEG *abstractif )
denjÉ”baliya,deÌnjÉ”baliya( enfant dresser PTCP.NEG *abstractif )
denjÃ²baliya,deÌnjÉ”baliya( enfant dresser PTCP.NEG *abstractif )
deÌnjugu,deÌnjugu( enfant mÃ©chant )
denjugu,deÌnjugu( enfant mÃ©chant )
deÌnjuguya,deÌnjuguya( Ã©goÃ¯ste [ enfant mÃ©chant ] *abstractif )
denjuguya,deÌnjuguya( Ã©goÃ¯ste [ enfant mÃ©chant ] *abstractif )
deÌnjuru,deÌnjuru( enfant corde )
denjuru,deÌnjuru( enfant corde )
deÌnkÉ›,deÌnkÉ›( enfant mÃ¢le )
denkÉ›,deÌnkÉ›( enfant mÃ¢le )
denkÃ¨,deÌnkÉ›( enfant mÃ¢le )
deÌnkelendÉ›Ì€mÉ›baa,deÌnkelendÉ›Ì€mÉ›baa( enfant un aider *agent occasionnel )
denkelendÉ›mÉ›baa,deÌnkelendÉ›Ì€mÉ›baa( enfant un aider *agent occasionnel )
denkelendÃ¨mÃ¨baa,deÌnkelendÉ›Ì€mÉ›baa( enfant un aider *agent occasionnel )
deÌnkelenfili,deÌnkelenfili( enfant un jeter )
denkelenfili,deÌnkelenfili( enfant un jeter )
dÉ›Ì€nkÉ›lÉ›ntu,dÉ›Ì€nkÉ›lÉ›ntuâ†’ÌŒvt.
dÉ›nkÉ›lÉ›ntu,dÉ›Ì€nkÉ›lÉ›ntuâ†’ÌŒvt.
dÃ¨nkÃ¨lÃ¨ntu,dÉ›Ì€nkÉ›lÉ›ntuâ†’ÌŒvt.
dÉ›Ì€nkÉ›lÉ›nya,dÉ›Ì€nkÉ›lÉ›nyaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dÉ›nkÉ›lÉ›nya,dÉ›Ì€nkÉ›lÉ›nyaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dÃ¨nkÃ¨lÃ¨nya,dÉ›Ì€nkÉ›lÉ›nyaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dÉ›ÌnkÉ›rÉ›fÉ›,dÉ›ÌnkÉ›rÉ›fÉ›( mettre.Ã .l'Ã©cart par.cÃ´tÃ© [ cÃ´tÃ© par ] )
dÉ›nkÉ›rÉ›fÉ›,dÉ›ÌnkÉ›rÉ›fÉ›( mettre.Ã .l'Ã©cart par.cÃ´tÃ© [ cÃ´tÃ© par ] )
dÃ¨nkÃ¨rÃ¨fÃ¨,dÉ›ÌnkÉ›rÉ›fÉ›( mettre.Ã .l'Ã©cart par.cÃ´tÃ© [ cÃ´tÃ© par ] )
dÉ›Ì€nkÉ›rÉ›nya,dÉ›Ì€nkÉ›rÉ›nyaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dÉ›nkÉ›rÉ›nya,dÉ›Ì€nkÉ›rÉ›nyaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
dÃ¨nkÃ¨rÃ¨nya,dÉ›Ì€nkÉ›rÉ›nyaâ†’ÌŒdaÌ€nkaniya.dÉ›Ì€nkÉ›lÉ›nya;daÌ€Å‹aniya;dÉ›Ì€ngÉ›nÉ›ya;dÉ›Ì€nkÉ›rÉ›nya;daÌ€nkunnaya;daÌ€nkannaya.
deÌnko,deÌnko( enfant affaire )
denko,deÌnko( enfant affaire )
deÌnkoro,deÌnkoroâ†’ÌŒâ†’ 1dÉ›Ìnkuru.
denkoro,deÌnkoroâ†’ÌŒâ†’ 1dÉ›Ìnkuru.
deÌnkun,deÌnkun( enfant tÃªte )
denkun,deÌnkun( enfant tÃªte )
deÌ€nkun,deÌ€nkunâ†’ÌŒâ†’ 1deÌ€ngu;dÉ›Ì€É›nkun;deÌ€enkun;jeÌ€enkun;jeÌ€ngu;jeÌ€nku.
deÌnkundi,deÌnkundi( enfant rasage.de.tÃªte [ tÃªte raser ] )
denkundi,deÌnkundi( enfant rasage.de.tÃªte [ tÃªte raser ] )
dÉ›Ìnkuru,dÉ›Ìnkuruâ†’ÌŒdeÌnkoro.dÉ›Ìnkuru.
dÉ›nkuru,dÉ›Ìnkuruâ†’ÌŒdeÌnkoro.dÉ›Ìnkuru.
dÃ¨nkuru,dÉ›Ìnkuruâ†’ÌŒdeÌnkoro.dÉ›Ìnkuru.
dÉ›ÌnlÉ›n,dÉ›ÌnlÉ›nâ†’ÌŒ
dÉ›nlÉ›n,dÉ›ÌnlÉ›nâ†’ÌŒ
dÃ¨nlÃ¨n,dÉ›ÌnlÉ›nâ†’ÌŒ
deÌnmarayÉ”rÉ”,deÌnmarayÉ”rÉ”( enfant garder lieu )
denmarayÉ”rÉ”,deÌnmarayÉ”rÉ”( enfant garder lieu )
denmarayÃ²rÃ²,deÌnmarayÉ”rÉ”( enfant garder lieu )
deÌnmasa,deÌnmasa( enfant roi )
denmasa,deÌnmasa( enfant roi )
deÌnmisÉ›n,deÌnmisÉ›n( enfant petit )
denmisÉ›n,deÌnmisÉ›n( enfant petit )
denmisÃ¨n,deÌnmisÉ›n( enfant petit )
deÌnmisÉ›nman,deÌnmisÉ›nman( enfant petit [ petit *adjectivateur ] )
denmisÉ›nman,deÌnmisÉ›nman( enfant petit [ petit *adjectivateur ] )
denmisÃ¨nman,deÌnmisÉ›nman( enfant petit [ petit *adjectivateur ] )
deÌnmisÉ›nnin,deÌnmisÉ›nnin( enfant petit *diminutif )
denmisÉ›nnin,deÌnmisÉ›nnin( enfant petit *diminutif )
denmisÃ¨nnin,deÌnmisÉ›nnin( enfant petit *diminutif )
deÌnmisÉ›nÉ²É”gÉ”n,deÌnmisÉ›nÉ²É”gÉ”n( enfant petit *partenaire rÃ©ciproque )
denmisÉ›nÉ²É”gÉ”n,deÌnmisÉ›nÉ²É”gÉ”n( enfant petit *partenaire rÃ©ciproque )
denmisÃ¨nnyÃ²gÃ²n,deÌnmisÉ›nÉ²É”gÉ”n( enfant petit *partenaire rÃ©ciproque )
deÌnmisÉ›nya,deÌnmisÉ›nya( enfant [ enfant petit ] *abstractif )
denmisÉ›nya,deÌnmisÉ›nya( enfant [ enfant petit ] *abstractif )
denmisÃ¨nya,deÌnmisÉ›nya( enfant [ enfant petit ] *abstractif )
deÌnmuso,deÌnmuso( enfant fÃ©minin )
denmuso,deÌnmuso( enfant fÃ©minin )
deÌnnaanina,deÌnnaanina( enfant cajoler *agent permanent )
dennaanina,deÌnnaanina( enfant cajoler *agent permanent )
deÌnnabÉ”nÉ›tÉ”gÉ”,deÌnnabÉ”nÉ›tÉ”gÉ”( enfant *nom de lieu malheur nom )
dennabÉ”nÉ›tÉ”gÉ”,deÌnnabÉ”nÉ›tÉ”gÉ”( enfant *nom de lieu malheur nom )
dennabÃ²nÃ¨tÃ²gÃ²,deÌnnabÉ”nÉ›tÉ”gÉ”( enfant *nom de lieu malheur nom )
deÌnnaminaden,deÌnnaminaden( enfant maintenir [ *causatif attraper ] enfant )deÌnnaminÉ›den.deÌnnÉ”minaden.
dennaminaden,deÌnnaminaden( enfant maintenir [ *causatif attraper ] enfant )deÌnnaminÉ›den.deÌnnÉ”minaden.
deÌnnaminÉ›den,deÌnnaminÉ›den( enfant maintenir [ *causatif attraper ] enfant )deÌnnaminaden;deÌnnÉ”minaden.
dennaminÉ›den,deÌnnaminÉ›den( enfant maintenir [ *causatif attraper ] enfant )deÌnnaminaden;deÌnnÉ”minaden.
dennaminÃ¨den,deÌnnaminÉ›den( enfant maintenir [ *causatif attraper ] enfant )deÌnnaminaden;deÌnnÉ”minaden.
dÉ›Ìnnan,dÉ›Ìnnan( mettre.Ã .l'Ã©cart *instrumental )
dÉ›nnan,dÉ›Ìnnan( mettre.Ã .l'Ã©cart *instrumental )
dÃ¨nnan,dÉ›Ìnnan( mettre.Ã .l'Ã©cart *instrumental )
deÌnÉ²É›Ì€rÉ›nin,deÌnÉ²É›Ì€rÉ›nin( enfant *diminutif )deÌnyÉ›Ì€rÉ›nin.deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
denÉ²É›rÉ›nin,deÌnÉ²É›Ì€rÉ›nin( enfant *diminutif )deÌnyÉ›Ì€rÉ›nin.deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
dennyÃ¨rÃ¨nin,deÌnÉ²É›Ì€rÉ›nin( enfant *diminutif )deÌnyÉ›Ì€rÉ›nin.deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
dÉ›Ìnni,dÉ›Ìnni( mettre.Ã .l'Ã©cart *nom d'action )
dÉ›nni,dÉ›Ìnni( mettre.Ã .l'Ã©cart *nom d'action )
dÃ¨nni,dÉ›Ìnni( mettre.Ã .l'Ã©cart *nom d'action )
deÌnnin,deÌnnin( enfant *diminutif )
dennin,deÌnnin( enfant *diminutif )
deÌnÉ²inÉ›nin,deÌnÉ²inÉ›nin( enfant *diminutif )deÌnyÉ›Ì€rÉ›nin.deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
denÉ²inÉ›nin,deÌnÉ²inÉ›nin( enfant *diminutif )deÌnyÉ›Ì€rÉ›nin.deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
dennyinÃ¨nin,deÌnÉ²inÉ›nin( enfant *diminutif )deÌnyÉ›Ì€rÉ›nin.deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
deÌnninkelen,deÌnninkelen( enfant *diminutif un )
denninkelen,deÌnninkelen( enfant *diminutif un )
deÌnnin-oÌ-deÌnnin,deÌnnin-oÌ-deÌnnin( enfant *diminutif *distributif enfant *diminutif )
dennin-o-dennin,deÌnnin-oÌ-deÌnnin( enfant *diminutif *distributif enfant *diminutif )
deÌnnÉ”minaden,deÌnnÉ”minaden( enfant maintenir [ *causatif attraper ] enfant )deÌnnaminÉ›den.deÌnnaminaden;deÌnnÉ”minaden.
dennÉ”minaden,deÌnnÉ”minaden( enfant maintenir [ *causatif attraper ] enfant )deÌnnaminÉ›den.deÌnnaminaden;deÌnnÉ”minaden.
dennÃ²minaden,deÌnnÉ”minaden( enfant maintenir [ *causatif attraper ] enfant )deÌnnaminÉ›den.deÌnnaminaden;deÌnnÉ”minaden.
deÌnntan,deÌnntan( enfant *privatif )
denntan,deÌnntan( enfant *privatif )
deÌnntanmuso,deÌnntanmuso( sans.enfant [ enfant *privatif ] femme )
denntanmuso,deÌnntanmuso( sans.enfant [ enfant *privatif ] femme )
deÌnntanya,deÌnntanya( sans.enfant [ enfant *privatif ] *abstractif )
denntanya,deÌnntanya( sans.enfant [ enfant *privatif ] *abstractif )
denÉ”n,DenÉ”nâ†’ÌŒ
denÃ²n,DenÉ”nâ†’ÌŒ
deÌnsaya,deÌnsaya( mort [ mourir *abstractif ] )
densaya,deÌnsaya( mort [ mourir *abstractif ] )
deÌnso,deÌnso( enfant maison )
denso,deÌnso( enfant maison )
deÌnsÉ”rÉ”,deÌnsÉ”rÉ”( enfant obtenir )
densÉ”rÉ”,deÌnsÉ”rÉ”( enfant obtenir )
densÃ²rÃ²,deÌnsÉ”rÉ”( enfant obtenir )
deÌnsÉ”rÉ”baliya,deÌnsÉ”rÉ”baliya( enfant obtenir PTCP.NEG *abstractif )
densÉ”rÉ”baliya,deÌnsÉ”rÉ”baliya( enfant obtenir PTCP.NEG *abstractif )
densÃ²rÃ²baliya,deÌnsÉ”rÉ”baliya( enfant obtenir PTCP.NEG *abstractif )
deÌnsu,deÌnsu( enfant cadavre )
densu,deÌnsu( enfant cadavre )
deÌnta,deÌnta( fructifier *participe potentiel )
denta,deÌnta( fructifier *participe potentiel )
deÌntigi,deÌntigi( enfant maÃ®tre )
dentigi,deÌntigi( enfant maÃ®tre )
deÌntigiya,deÌntigiya( personne.fÃ©conde [ enfant maÃ®tre ] *abstractif )vt.
dentigiya,deÌntigiya( personne.fÃ©conde [ enfant maÃ®tre ] *abstractif )vt.
dÉ›Ìnw,dÉ›Ìnwâ†’ÌŒteÌwu.deÌwu.
dÉ›nw,dÉ›Ìnwâ†’ÌŒteÌwu.deÌwu.
dÃ¨nw,dÉ›Ìnwâ†’ÌŒteÌwu.deÌwu.
deÌnwolobali,deÌnwolobali( enfant accoucher PTCP.NEG )
denwolobali,deÌnwolobali( enfant accoucher PTCP.NEG )
deÌnwolobaliya,deÌnwolobaliya( sans.enfants [ enfant accoucher PTCP.NEG ] *abstractif )
denwolobaliya,deÌnwolobaliya( sans.enfants [ enfant accoucher PTCP.NEG ] *abstractif )
deÌnwolomuso,deÌnwolomuso( enfant accoucher femme )
denwolomuso,deÌnwolomuso( enfant accoucher femme )
deÌnwolonugu,deÌnwolonugu( enfant accoucher intestin )
denwolonugu,deÌnwolonugu( enfant accoucher intestin )
deÌnya,deÌnya( enfant *abstractif )
denya,deÌnya( enfant *abstractif )
deÌnyÉ›Ì€nin,deÌnyÉ›Ì€nin( enfant *diminutif )deÌnyÉ›Ì€rÉ›nin.deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
denyÉ›nin,deÌnyÉ›Ì€nin( enfant *diminutif )deÌnyÉ›Ì€rÉ›nin.deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
denyÃ¨nin,deÌnyÉ›Ì€nin( enfant *diminutif )deÌnyÉ›Ì€rÉ›nin.deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
deÌnyÉ›Ì€rÉ›nin,deÌnyÉ›Ì€rÉ›nin( enfant *diminutif )deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
denyÉ›rÉ›nin,deÌnyÉ›Ì€rÉ›nin( enfant *diminutif )deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
denyÃ¨rÃ¨nin,deÌnyÉ›Ì€rÉ›nin( enfant *diminutif )deÌnÉ²É›Ì€rÉ›nin;deÌnyÉ›Ì€nin;deÌnÉ²inÉ›nin.
depariteman,deparitemanâ†’ÌŒâ†’ 1
depilase,depilaseâ†’ÌŒâ†’ 4
deÌ€pite,deÌ€piteâ†’ÌŒâ†’ 147
depite,deÌ€piteâ†’ÌŒâ†’ 147
deÌ€pitebulon,deÌ€pitebulon( dÃ©putÃ© antichambre )
depitebulon,deÌ€pitebulon( dÃ©putÃ© antichambre )
deÌ€re,deÌ€reâ†’ÌŒnteÌ€le.nteÌ€re;deÌ€re.
dere,deÌ€reâ†’ÌŒnteÌ€le.nteÌ€re;deÌ€re.
dÉ›ÌrÉ›,dÉ›ÌrÉ›â†’ÌŒâ†’ 229
dÉ›rÉ›,dÉ›ÌrÉ›â†’ÌŒâ†’ 229
dÃ¨rÃ¨,dÉ›ÌrÉ›â†’ÌŒâ†’ 229
dÉ›Ì€rÉ›,dÉ›Ì€rÉ›â†’ÌŒâ†’ 12vt.dÉ›Ì€rÉ›n.
dÉ›ÌrÉ›É›,dÉ›ÌrÉ›É›â†’ÌŒdÉ›ÌrrÉ›.dÉ›ÌrÉ›tÉ›tÉ›;dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
dÉ›rÉ›É›,dÉ›ÌrÉ›É›â†’ÌŒdÉ›ÌrrÉ›.dÉ›ÌrÉ›tÉ›tÉ›;dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
dÃ¨rÃ¨e,dÉ›ÌrÉ›É›â†’ÌŒdÉ›ÌrrÉ›.dÉ›ÌrÉ›tÉ›tÉ›;dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
deÌren,deÌrenâ†’ÌŒvr.
deren,deÌrenâ†’ÌŒvr.
dÉ›Ì€rÉ›n,dÉ›Ì€rÉ›nâ†’ÌŒvt.dÉ›Ì€rÉ›.dÉ›Ì€rÉ›n.
dÉ›rÉ›n,dÉ›Ì€rÉ›nâ†’ÌŒvt.dÉ›Ì€rÉ›.dÉ›Ì€rÉ›n.
dÃ¨rÃ¨n,dÉ›Ì€rÉ›nâ†’ÌŒvt.dÉ›Ì€rÉ›.dÉ›Ì€rÉ›n.
dÉ›ÌrÉ›si,dÉ›ÌrÉ›siâ†’ÌŒâ†’ 1
dÉ›rÉ›si,dÉ›ÌrÉ›siâ†’ÌŒâ†’ 1
dÃ¨rÃ¨si,dÉ›ÌrÉ›siâ†’ÌŒâ†’ 1
dÉ›ÌrÉ›tÉ›tÉ›,dÉ›ÌrÉ›tÉ›tÉ›â†’ÌŒdÉ›ÌrrÉ›.dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
dÉ›rÉ›tÉ›tÉ›,dÉ›ÌrÉ›tÉ›tÉ›â†’ÌŒdÉ›ÌrrÉ›.dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
dÃ¨rÃ¨tÃ¨tÃ¨,dÉ›ÌrÉ›tÉ›tÉ›â†’ÌŒdÉ›ÌrrÉ›.dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
dÉ›ÌrrÉ›,dÉ›ÌrrÉ›â†’ÌŒdÉ›ÌrÉ›tÉ›tÉ›;dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
dÉ›rrÉ›,dÉ›ÌrrÉ›â†’ÌŒdÉ›ÌrÉ›tÉ›tÉ›;dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
dÃ¨rrÃ¨,dÉ›ÌrrÉ›â†’ÌŒdÉ›ÌrÉ›tÉ›tÉ›;dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
dÉ›ÌrsaÌ€laÌm,DÉ›ÌrsaÌ€laÌmâ†’ÌŒ
dÉ›rsalam,DÉ›ÌrsaÌ€laÌmâ†’ÌŒ
dÃ¨rsalam,DÉ›ÌrsaÌ€laÌmâ†’ÌŒ
deÌsanburu,deÌsanburuâ†’ÌŒâ†’ 12Source :fr : dÃ©cembre.
desanburu,deÌsanburuâ†’ÌŒâ†’ 12Source :fr : dÃ©cembre.
deÌsantaralizasÉ”n,deÌsantaralizasÉ”nâ†’ÌŒâ†’ 39
desantaralizasÉ”n,deÌsantaralizasÉ”nâ†’ÌŒâ†’ 39
desantaralizasÃ²n,deÌsantaralizasÉ”nâ†’ÌŒâ†’ 39
deÌsantaralize,deÌsantaralizeâ†’ÌŒ
desantaralize,deÌsantaralizeâ†’ÌŒ
dÉ›ÌsÉ›,dÉ›ÌsÉ›â†’ÌŒâ†’ 315â†’n : 15
dÉ›sÉ›,dÉ›ÌsÉ›â†’ÌŒâ†’ 315â†’n : 15
dÃ¨sÃ¨,dÉ›ÌsÉ›â†’ÌŒâ†’ 315â†’n : 15
dÉ›Ì€sÉ›,dÉ›Ì€sÉ›â†’ÌŒâ†’ 1
dÉ›ÌsÉ›baatÉ”,dÉ›ÌsÉ›baatÉ”( Ã©chouer *agent occasionnel *statif )Voir entrÃ©e principale :dÉ›ÌsÉ›bagatÉ”.
dÉ›sÉ›baatÉ”,dÉ›ÌsÉ›baatÉ”( Ã©chouer *agent occasionnel *statif )Voir entrÃ©e principale :dÉ›ÌsÉ›bagatÉ”.
dÃ¨sÃ¨baatÃ²,dÉ›ÌsÉ›baatÉ”( Ã©chouer *agent occasionnel *statif )Voir entrÃ©e principale :dÉ›ÌsÉ›bagatÉ”.
dÉ›ÌsÉ›bagatÉ”,dÉ›ÌsÉ›bagatÉ”( Ã©chouer *agent occasionnel *statif )dÉ›ÌsÉ›baatÉ”.
dÉ›sÉ›bagatÉ”,dÉ›ÌsÉ›bagatÉ”( Ã©chouer *agent occasionnel *statif )dÉ›ÌsÉ›baatÉ”.
dÃ¨sÃ¨bagatÃ²,dÉ›ÌsÉ›bagatÉ”( Ã©chouer *agent occasionnel *statif )dÉ›ÌsÉ›baatÉ”.
dÉ›ÌsÉ›lan,dÉ›ÌsÉ›lan( tailler *instrumental )
dÉ›sÉ›lan,dÉ›ÌsÉ›lan( tailler *instrumental )
dÃ¨sÃ¨lan,dÉ›ÌsÉ›lan( tailler *instrumental )
desÉ›n,desÉ›nâ†’ÌŒ
desÃ¨n,desÉ›nâ†’ÌŒ
dÉ›ÌsÉ›n,dÉ›ÌsÉ›nâ†’ÌŒâ†’ 1â†’n : 1vt.Voir entrÃ©e principale :dÉ›ÌsÉ›.
dÉ›sÉ›n,dÉ›ÌsÉ›nâ†’ÌŒâ†’ 1â†’n : 1vt.Voir entrÃ©e principale :dÉ›ÌsÉ›.
dÃ¨sÃ¨n,dÉ›ÌsÉ›nâ†’ÌŒâ†’ 1â†’n : 1vt.Voir entrÃ©e principale :dÉ›ÌsÉ›.
dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”,dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”( Ã©chouer *je mÃªme sous )dÉ›ÌsÉ›-nÌ-yÉ›Ì€rÉ›-kÉ”ÌrÉ”.dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”.
dÉ›sÉ›nyÉ›rÉ›kÉ”rÉ”,dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”( Ã©chouer *je mÃªme sous )dÉ›ÌsÉ›-nÌ-yÉ›Ì€rÉ›-kÉ”ÌrÉ”.dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”.
dÃ¨sÃ¨nyÃ¨rÃ¨kÃ²rÃ²,dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”( Ã©chouer *je mÃªme sous )dÉ›ÌsÉ›-nÌ-yÉ›Ì€rÉ›-kÉ”ÌrÉ”.dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”.
dÉ›ÌsÉ›-nÌ-yÉ›Ì€rÉ›-kÉ”ÌrÉ”,dÉ›ÌsÉ›-nÌ-yÉ›Ì€rÉ›-kÉ”ÌrÉ”( Ã©chouer *je mÃªme sous )dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”.
dÉ›sÉ›-n-yÉ›rÉ›-kÉ”rÉ”,dÉ›ÌsÉ›-nÌ-yÉ›Ì€rÉ›-kÉ”ÌrÉ”( Ã©chouer *je mÃªme sous )dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”.
dÃ¨sÃ¨-n-yÃ¨rÃ¨-kÃ²rÃ²,dÉ›ÌsÉ›-nÌ-yÉ›Ì€rÉ›-kÉ”ÌrÉ”( Ã©chouer *je mÃªme sous )dÉ›ÌsÉ›nyÉ›Ì€rÉ›kÉ”ÌrÉ”.
dÉ›Ì€si,dÉ›Ì€siâ†’ÌŒâ†’n : 1daÌ€si.dÉ›Ì€si.
dÉ›si,dÉ›Ì€siâ†’ÌŒâ†’n : 1daÌ€si.dÉ›Ì€si.
dÃ¨si,dÉ›Ì€siâ†’ÌŒâ†’n : 1daÌ€si.dÉ›Ì€si.
desilitiri,desilitiriâ†’ÌŒâ†’ 3
desimÉ›tÉ›rÉ›,desimÉ›tÉ›rÉ›â†’ÌŒâ†’ 12
desimÃ¨tÃ¨rÃ¨,desimÉ›tÉ›rÉ›â†’ÌŒâ†’ 12
deÌtayi,deÌtayiâ†’ÌŒ
detayi,deÌtayiâ†’ÌŒ
deteba,Detebaâ†’ÌŒ
dewaliyasÉ”n,dewaliyasÉ”nâ†’ÌŒ
dewaliyasÃ²n,dewaliyasÉ”nâ†’ÌŒ
dewelopeman,dewelopemanâ†’ÌŒ
deÌwu,deÌwuâ†’ÌŒâ†’ 14
dewu,deÌwuâ†’ÌŒâ†’ 14
deÌ€yÉ›fu,DeÌ€yÉ›fuâ†’ÌŒâ†’ 2Voir entrÃ©e principale :deÌ€yÉ›fu.
deyÉ›fu,DeÌ€yÉ›fuâ†’ÌŒâ†’ 2Voir entrÃ©e principale :deÌ€yÉ›fu.
deyÃ¨fu,DeÌ€yÉ›fuâ†’ÌŒâ†’ 2Voir entrÃ©e principale :deÌ€yÉ›fu.
dezÉ›mu,dezÉ›muâ†’ÌŒ
dezÃ¨mu,dezÉ›muâ†’ÌŒ
dezÉ›ri,dezÉ›riâ†’ÌŒ
dezÃ¨ri,dezÉ›riâ†’ÌŒ
deziyÉ›mu,deziyÉ›muâ†’ÌŒ
deziyÃ¨mu,deziyÉ›muâ†’ÌŒ
dezusitisi,dezusitisiâ†’ÌŒVoir entrÃ©e principale :zusitisi.
diÌ,diÌâ†’ÌŒâ†’ 92
di,diÌâ†’ÌŒâ†’ 92
diÌ€,diÌ€â†’ÌŒâ†’ 649
diÌbagan,diÌbagan( miel sans.sauce )diÌbanga.
dibagan,diÌbagan( miel sans.sauce )diÌbanga.
diÌbanga,diÌbanga( miel sans.sauce )Voir entrÃ©e principale :diÌbagan.
dibanga,diÌbanga( miel sans.sauce )Voir entrÃ©e principale :diÌbagan.
diÌbara,diÌbara( miel calebasse )
dibara,diÌbara( miel calebasse )
diÌbi,diÌbiâ†’ÌŒâ†’ 24
dibi,diÌbiâ†’ÌŒâ†’ 24
diÌ€bi,diÌ€biâ†’ÌŒâ†’ 148
diÌbida,diÌbida( four bouche )
dibida,diÌbida( four bouche )
dibidanin,Dibidaninâ†’ÌŒ
diÌbiden,diÌbiden( four enfant )
dibiden,diÌbiden( four enfant )
diÌ€bidibi,diÌ€bidibiâ†’ÌŒâ†’ 3
dibidibi,diÌ€bidibiâ†’ÌŒâ†’ 3
diÌ€bi-dibi,diÌ€bi-dibi( Ãªtre.obscur Ãªtre.obscur )diÌ€bidiÌ€bi;diÌ€ibidiÌ€ibi.
dibi-dibi,diÌ€bi-dibi( Ãªtre.obscur Ãªtre.obscur )diÌ€bidiÌ€bi;diÌ€ibidiÌ€ibi.
diÌ€bidiÌ€bi,diÌ€bidiÌ€bi( Ãªtre.obscur Ãªtre.obscur )diÌ€bi-dibi.diÌ€bidiÌ€bi;diÌ€ibidiÌ€ibi.
dibidibi,diÌ€bidiÌ€bi( Ãªtre.obscur Ãªtre.obscur )diÌ€bi-dibi.diÌ€bidiÌ€bi;diÌ€ibidiÌ€ibi.
diÌbijiri,diÌbijiri( four arbre )
dibijiri,diÌbijiri( four arbre )
diÌ€bilan,diÌ€bilan( Ãªtre.obscur *instrumental )
dibilan,diÌ€bilan( Ãªtre.obscur *instrumental )
diÌ€binin,diÌ€binin( obscuritÃ© *diminutif )
dibinin,diÌ€binin( obscuritÃ© *diminutif )
diÌbiri,diÌbiriâ†’ÌŒâ†’ 7
dibiri,diÌbiriâ†’ÌŒâ†’ 7
diÌbÉ”,diÌbÉ”( miel sortie )
dibÉ”,diÌbÉ”( miel sortie )
dibÃ²,diÌbÉ”( miel sortie )
diboli,Diboliâ†’ÌŒ
diboromuru,diboromuruâ†’ÌŒâ†’ 1Voir entrÃ©e principale :boromuru.
diÌ€dadi,diÌ€dadiâ†’ÌŒâ†’ 1
didadi,diÌ€dadiâ†’ÌŒâ†’ 1
diÌdÉ›gÉ›,diÌdÉ›gÉ›( miel brouet )
didÉ›gÉ›,diÌdÉ›gÉ›( miel brouet )
didÃ¨gÃ¨,diÌdÉ›gÉ›( miel brouet )
diÌden,diÌden( miel enfant )
diden,diÌden( miel enfant )
diÌdentÉ”,diÌdentÉ”( abeille [ miel enfant ] *statif )jiÌdentÉ”.
didentÉ”,diÌdentÉ”( abeille [ miel enfant ] *statif )jiÌdentÉ”.
didentÃ²,diÌdentÉ”( abeille [ miel enfant ] *statif )jiÌdentÉ”.
diÌdidi,diÌdidiâ†’ÌŒ
dididi,diÌdidiâ†’ÌŒ
didÉ”rÉ”zÉ›ni,didÉ”rÉ”zÉ›niâ†’ÌŒâ†’ 1Voir entrÃ©e principale :idÉ”rÉ”zÉ›ni.
didÃ²rÃ²zÃ¨ni,didÉ”rÉ”zÉ›niâ†’ÌŒâ†’ 1Voir entrÃ©e principale :idÉ”rÉ”zÉ›ni.
diÌdÉ”rÉ”zÉ›ni,diÌdÉ”rÉ”zÉ›niâ†’ÌŒâ†’ 1iÌdorozÉ›ni.iÌdÉ”rÉ”zÉ›ni;diÌdÉ”rÉ”zÉ›ni;hiÌdorozÉ›ni.Fr. hydrogÃ¨ne
didÉ”rÉ”zÉ›ni,diÌdÉ”rÉ”zÉ›niâ†’ÌŒâ†’ 1iÌdorozÉ›ni.iÌdÉ”rÉ”zÉ›ni;diÌdÉ”rÉ”zÉ›ni;hiÌdorozÉ›ni.Fr. hydrogÃ¨ne
difenidaramini,difenidaraminiâ†’ÌŒâ†’ 14
difenilidantoyini,difenilidantoyiniâ†’ÌŒâ†’ 2
difenÉ”kisilati,difenÉ”kisilatiâ†’ÌŒâ†’ 2
difenÃ²kisilati,difenÉ”kisilatiâ†’ÌŒâ†’ 2
diÌga,diÌgaâ†’ÌŒ
diga,diÌgaâ†’ÌŒ
digato,Digatoâ†’ÌŒ
dige,digeâ†’ÌŒ
diÌgi,diÌgiâ†’ÌŒâ†’ 27vt.
digi,diÌgiâ†’ÌŒâ†’ 27vt.
diÌ€gon,diÌ€gonâ†’ÌŒâ†’ 1
digon,diÌ€gonâ†’ÌŒâ†’ 1
diÌ€ibidiÌ€ibi,diÌ€ibidiÌ€ibi( Ãªtre.obscur Ãªtre.obscur )diÌ€bi-dibi.diÌ€bidiÌ€bi;diÌ€ibidiÌ€ibi.
diibidiibi,diÌ€ibidiÌ€ibi( Ãªtre.obscur Ãªtre.obscur )diÌ€bi-dibi.diÌ€bidiÌ€bi;diÌ€ibidiÌ€ibi.
diÌilidiili,diÌilidiiliâ†’ÌŒ
diilidiili,diÌilidiiliâ†’ÌŒ
diÌina,diÌinaâ†’ÌŒdiÌinÉ›.diÌina.ar: din = religion
diina,diÌinaâ†’ÌŒdiÌinÉ›.diÌina.ar: din = religion
diÌinÉ›,diÌinÉ›â†’ÌŒâ†’ 131diÌina.ar: din = religion
diinÉ›,diÌinÉ›â†’ÌŒâ†’ 131diÌina.ar: din = religion
diinÃ¨,diÌinÉ›â†’ÌŒâ†’ 131diÌina.ar: din = religion
diÌinÉ›jugu,diÌinÉ›jugu( religion mÃ©chant )
diinÉ›jugu,diÌinÉ›jugu( religion mÃ©chant )
diinÃ¨jugu,diÌinÉ›jugu( religion mÃ©chant )
diÌinÉ›É²É›mÉ”gÉ”,diÌinÉ›É²É›mÉ”gÉ”( religion dirigeant [ oeil homme ] )
diinÉ›É²É›mÉ”gÉ”,diÌinÉ›É²É›mÉ”gÉ”( religion dirigeant [ oeil homme ] )
diinÃ¨nyÃ¨mÃ²gÃ²,diÌinÉ›É²É›mÉ”gÉ”( religion dirigeant [ oeil homme ] )
diÌji,diÌji( miel eau )
diji,diÌji( miel eau )
dikani,Dikaniâ†’ÌŒ
diÌkisÉ›,diÌkisÉ›( miel grain )
dikisÉ›,diÌkisÉ›( miel grain )
dikisÃ¨,diÌkisÉ›( miel grain )
dikko,Dikkoâ†’ÌŒDikÉ”;Diko.
diko,Dikoâ†’ÌŒDikko.DikÉ”.
dikÉ”,DikÉ”â†’ÌŒDikko.Diko.
dikÃ²,DikÉ”â†’ÌŒDikko.Diko.
diÌkoÌ€len,diÌkoÌ€len( miel laver *participe rÃ©sultatif )
dikolen,diÌkoÌ€len( miel laver *participe rÃ©sultatif )
dikulÉ”kisisilini,dikulÉ”kisisiliniâ†’ÌŒâ†’n.prop : 17
dikulÃ²kisisilini,dikulÉ”kisisiliniâ†’ÌŒâ†’n.prop : 17
diÌla,diÌlaâ†’ÌŒâ†’ 725â†’n : 220vt.diÌlan.diÌla;biÌla;dlaÌ;dlaÌn.
dila,diÌlaâ†’ÌŒâ†’ 725â†’n : 220vt.diÌlan.diÌla;biÌla;dlaÌ;dlaÌn.
diÌlan,diÌlanâ†’ÌŒâ†’ 508â†’n : 224vt.diÌla;biÌla;dlaÌ;dlaÌn.
dilan,diÌlanâ†’ÌŒâ†’ 508â†’n : 224vt.diÌla;biÌla;dlaÌ;dlaÌn.
diÌlannabana,diÌlannabana( lit [ poser *instrumental ] Ã  maladie )daÌlannabana;dlaÌnnabana.
dilannabana,diÌlannabana( lit [ poser *instrumental ] Ã  maladie )daÌlannabana;dlaÌnnabana.
dilaye,Dilayeâ†’ÌŒ
diÌli,diÌliâ†’ÌŒâ†’ 46giÌli;biÌli;dliÌ;liÌli.
dili,diÌliâ†’ÌŒâ†’ 46giÌli;biÌli;dliÌ;liÌli.
diÌlisÉ›bÉ›n,diÌlisÉ›bÉ›n( action.de.donner [ donner *nom d'action ] Ã©crit )
dilisÉ›bÉ›n,diÌlisÉ›bÉ›n( action.de.donner [ donner *nom d'action ] Ã©crit )
dilisÃ¨bÃ¨n,diÌlisÉ›bÉ›n( action.de.donner [ donner *nom d'action ] Ã©crit )
dilokisanidi,dilokisanidiâ†’ÌŒâ†’ 10
dimansi,dimansiâ†’ÌŒSource :fr.
dimÉ›nidaranati,dimÉ›nidaranatiâ†’ÌŒâ†’ 7
dimÃ¨nidaranati,dimÉ›nidaranatiâ†’ÌŒâ†’ 7
diÌmi,diÌmiâ†’ÌŒâ†’ 602diÌmin.
dimi,diÌmiâ†’ÌŒâ†’ 602diÌmin.
diÌmibaatÉ”,diÌmibaatÉ”( souffrance *agent occasionnel *statif )Voir entrÃ©e principale :diÌmibagatÉ”.
dimibaatÉ”,diÌmibaatÉ”( souffrance *agent occasionnel *statif )Voir entrÃ©e principale :diÌmibagatÉ”.
dimibaatÃ²,diÌmibaatÉ”( souffrance *agent occasionnel *statif )Voir entrÃ©e principale :diÌmibagatÉ”.
diÌmibagatÉ”,diÌmibagatÉ”( souffrance *agent occasionnel *statif )diÌmibaatÉ”.
dimibagatÉ”,diÌmibagatÉ”( souffrance *agent occasionnel *statif )diÌmibaatÉ”.
dimibagatÃ²,diÌmibagatÉ”( souffrance *agent occasionnel *statif )diÌmibaatÉ”.
diÌmidon,diÌmidon( souffrance entrer )diÌmindon.
dimidon,diÌmidon( souffrance entrer )diÌmindon.
diÌmikÉ”rÉ”bÉ”,diÌmikÉ”rÉ”bÉ”( souffrance essayer [ dessous sortir ] )
dimikÉ”rÉ”bÉ”,diÌmikÉ”rÉ”bÉ”( souffrance essayer [ dessous sortir ] )
dimikÃ²rÃ²bÃ²,diÌmikÉ”rÉ”bÉ”( souffrance essayer [ dessous sortir ] )
diÌmimadalan,diÌmimadalan( souffrance incliner [ *connecteur poser ] *instrumental )
dimimadalan,diÌmimadalan( souffrance incliner [ *connecteur poser ] *instrumental )
diÌmin,diÌminâ†’ÌŒâ†’ 1diÌmi.diÌmin.
dimin,diÌminâ†’ÌŒâ†’ 1diÌmi.diÌmin.
diÌmindon,diÌmindon( souffrance entrer )diÌmidon.diÌmindon.
dimindon,diÌmindon( souffrance entrer )diÌmidon.diÌmindon.
diÌmiya,diÌmiya( souffrance *abstractif )
dimiya,diÌmiya( souffrance *abstractif )
diÌmÉ”gÉ”,diÌmÉ”gÉ”â†’ÌŒâ†’ 97liÌmÉ”gÉ”.
dimÉ”gÉ”,diÌmÉ”gÉ”â†’ÌŒâ†’ 97liÌmÉ”gÉ”.
dimÃ²gÃ²,diÌmÉ”gÉ”â†’ÌŒâ†’ 97liÌmÉ”gÉ”.
diÌ€na,diÌ€naâ†’ÌŒVoir entrÃ©e principale :diÌ€ndan.
dina,diÌ€naâ†’ÌŒVoir entrÃ©e principale :diÌ€ndan.
diÌÉ²aga,diÌÉ²aga( miel rÃ©sidu )
diÉ²aga,diÌÉ²aga( miel rÃ©sidu )
dinyaga,diÌÉ²aga( miel rÃ©sidu )
dinari,dinariâ†’ÌŒâ†’ 1
dinbali,Dinbaliâ†’ÌŒ
diÌ€ndan,diÌ€ndanâ†’ÌŒâ†’ 2diÌ€na.
dindan,diÌ€ndanâ†’ÌŒâ†’ 2diÌ€na.
diÌÉ²É›,diÌÉ²É›â†’ÌŒâ†’ 1631diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
diÉ²É›,diÌÉ²É›â†’ÌŒâ†’ 1631diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
dinyÃ¨,diÌÉ²É›â†’ÌŒâ†’ 1631diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
diÌ€É²É›,diÌ€É²É›â†’ÌŒâ†’ 35jÉ›Ì€n.diÌ€É²É›.
diÌÉ²É›den,diÌÉ²É›den( monde enfant )diÌyÉ›nden.
diÉ²É›den,diÌÉ²É›den( monde enfant )diÌyÉ›nden.
dinyÃ¨den,diÌÉ²É›den( monde enfant )diÌyÉ›nden.
diÌÉ²É›denya,diÌÉ²É›denya( bon.vivant [ monde enfant ] *abstractif )diÌyÉ›ndenya.
diÉ²É›denya,diÌÉ²É›denya( bon.vivant [ monde enfant ] *abstractif )diÌyÉ›ndenya.
dinyÃ¨denya,diÌÉ²É›denya( bon.vivant [ monde enfant ] *abstractif )diÌyÉ›ndenya.
diÌÉ²É›laban,diÌÉ²É›laban( monde fin [ *causatif terminer ] )diÌyÉ›nlaban.
diÉ²É›laban,diÌÉ²É›laban( monde fin [ *causatif terminer ] )diÌyÉ›nlaban.
dinyÃ¨laban,diÌÉ²É›laban( monde fin [ *causatif terminer ] )diÌyÉ›nlaban.
diÌÉ²É›latigÉ›,diÌÉ²É›latigÉ›( monde faire.passer [ *causatif couper ] )diÌÉ²É›natigÉ›.diÌyÉ›nnatigÉ›;jyÉ›ÌnlatigÉ›.
diÉ²É›latigÉ›,diÌÉ²É›latigÉ›( monde faire.passer [ *causatif couper ] )diÌÉ²É›natigÉ›.diÌyÉ›nnatigÉ›;jyÉ›ÌnlatigÉ›.
dinyÃ¨latigÃ¨,diÌÉ²É›latigÉ›( monde faire.passer [ *causatif couper ] )diÌÉ²É›natigÉ›.diÌyÉ›nnatigÉ›;jyÉ›ÌnlatigÉ›.
diÌÉ²É›nabÉ”,diÌÉ²É›nabÉ”( monde Ã  sortir )diÌyÉ›nnabÉ”;jiÌÉ²É›nabÉ”.
diÉ²É›nabÉ”,diÌÉ²É›nabÉ”( monde Ã  sortir )diÌyÉ›nnabÉ”;jiÌÉ²É›nabÉ”.
dinyÃ¨nabÃ²,diÌÉ²É›nabÉ”( monde Ã  sortir )diÌyÉ›nnabÉ”;jiÌÉ²É›nabÉ”.
diÌÉ²É›natigÉ›,diÌÉ²É›natigÉ›( monde faire.passer [ *causatif couper ] )diÌÉ²É›latigÉ›;diÌyÉ›nnatigÉ›;jyÉ›ÌnlatigÉ›.
diÉ²É›natigÉ›,diÌÉ²É›natigÉ›( monde faire.passer [ *causatif couper ] )diÌÉ²É›latigÉ›;diÌyÉ›nnatigÉ›;jyÉ›ÌnlatigÉ›.
dinyÃ¨natigÃ¨,diÌÉ²É›natigÉ›( monde faire.passer [ *causatif couper ] )diÌÉ²É›latigÉ›;diÌyÉ›nnatigÉ›;jyÉ›ÌnlatigÉ›.
diÌÉ²É›selekenaani,diÌÉ²É›selekenaani( monde angle quatre )
diÉ²É›selekenaani,diÌÉ²É›selekenaani( monde angle quatre )
dinyÃ¨selekenaani,diÌÉ²É›selekenaani( monde angle quatre )
diÌÉ²É›so,diÌÉ²É›so( monde maison )
diÉ²É›so,diÌÉ²É›so( monde maison )
dinyÃ¨so,diÌÉ²É›so( monde maison )
diÌÉ²É›sosigi,diÌÉ²É›sosigi( monde [ monde maison ] position.assise )diÌyÉ›nsosigi.
diÉ²É›sosigi,diÌÉ²É›sosigi( monde [ monde maison ] position.assise )diÌyÉ›nsosigi.
dinyÃ¨sosigi,diÌÉ²É›sosigi( monde [ monde maison ] position.assise )diÌyÉ›nsosigi.
diÌÉ²É›wuli,diÌÉ²É›wuli( monde se.lever )diÌyÉ›nwuli.
diÉ²É›wuli,diÌÉ²É›wuli( monde se.lever )diÌyÉ›nwuli.
dinyÃ¨wuli,diÌÉ²É›wuli( monde se.lever )diÌyÉ›nwuli.
diÌ€ngÉ›,diÌ€ngÉ›â†’ÌŒâ†’ 239diÌ€ngÉ›n.
dingÉ›,diÌ€ngÉ›â†’ÌŒâ†’ 239diÌ€ngÉ›n.
dingÃ¨,diÌ€ngÉ›â†’ÌŒâ†’ 239diÌ€ngÉ›n.
diÌ€ngÉ›n,diÌ€ngÉ›nâ†’ÌŒâ†’ 6diÌ€ngÉ›.diÌ€ngÉ›n.
dingÉ›n,diÌ€ngÉ›nâ†’ÌŒâ†’ 6diÌ€ngÉ›.diÌ€ngÉ›n.
dingÃ¨n,diÌ€ngÉ›nâ†’ÌŒâ†’ 6diÌ€ngÉ›.diÌ€ngÉ›n.
diÌ€ngÉ”,diÌ€ngÉ”â†’ÌŒâ†’ 2
dingÉ”,diÌ€ngÉ”â†’ÌŒâ†’ 2
dingÃ²,diÌ€ngÉ”â†’ÌŒâ†’ 2
diÌnkamo,diÌnkamo( miel pollen )
dinkamo,diÌnkamo( miel pollen )
diÌnÌmaÌ€,diÌnÌmaÌ€( donner *je *Ã  )
dinma,diÌnÌmaÌ€( donner *je *Ã  )
diÌnÉ”Ì€nÉ”,diÌnÉ”Ì€nÉ”( miel jus )diÌ-nÉ”Ì€É”nÉ”.diÌnÉ”Ì€É”nÉ”.
dinÉ”nÉ”,diÌnÉ”Ì€nÉ”( miel jus )diÌ-nÉ”Ì€É”nÉ”.diÌnÉ”Ì€É”nÉ”.
dinÃ²nÃ²,diÌnÉ”Ì€nÉ”( miel jus )diÌ-nÉ”Ì€É”nÉ”.diÌnÉ”Ì€É”nÉ”.
diÌnÉ”Ì€É”nÉ”,diÌnÉ”Ì€É”nÉ”( miel jus )diÌ-nÉ”Ì€É”nÉ”.diÌnÉ”Ì€É”nÉ”;diÌnÉ”Ì€nÉ”.
dinÉ”É”nÉ”,diÌnÉ”Ì€É”nÉ”( miel jus )diÌ-nÉ”Ì€É”nÉ”.diÌnÉ”Ì€É”nÉ”;diÌnÉ”Ì€nÉ”.
dinÃ²onÃ²,diÌnÉ”Ì€É”nÉ”( miel jus )diÌ-nÉ”Ì€É”nÉ”.diÌnÉ”Ì€É”nÉ”;diÌnÉ”Ì€nÉ”.
diÌ-nÉ”Ì€É”nÉ”,diÌ-nÉ”Ì€É”nÉ”( miel jus )diÌnÉ”Ì€É”nÉ”;diÌnÉ”Ì€nÉ”.
di-nÉ”É”nÉ”,diÌ-nÉ”Ì€É”nÉ”( miel jus )diÌnÉ”Ì€É”nÉ”;diÌnÉ”Ì€nÉ”.
di-nÃ²onÃ²,diÌ-nÉ”Ì€É”nÉ”( miel jus )diÌnÉ”Ì€É”nÉ”;diÌnÉ”Ì€nÉ”.
diparÉ”pisi,diparÉ”pisiâ†’ÌŒ
diparÃ²pisi,diparÉ”pisiâ†’ÌŒ
diÌpilÉ”mu,diÌpilÉ”muâ†’ÌŒdiÌpulÉ”mu.diÌpilÉ”mu.Fr. diplÃ´me
dipilÉ”mu,diÌpilÉ”muâ†’ÌŒdiÌpulÉ”mu.diÌpilÉ”mu.Fr. diplÃ´me
dipilÃ²mu,diÌpilÉ”muâ†’ÌŒdiÌpulÉ”mu.diÌpilÉ”mu.Fr. diplÃ´me
dipÉ”lÉ”mu,dipÉ”lÉ”muâ†’ÌŒVoir entrÃ©e principale :diÌpulÉ”mu.
dipÃ²lÃ²mu,dipÉ”lÉ”muâ†’ÌŒVoir entrÃ©e principale :diÌpulÉ”mu.
diÌpulÉ”mu,diÌpulÉ”muâ†’ÌŒâ†’ 6diÌpilÉ”mu.Fr. diplÃ´me
dipulÉ”mu,diÌpulÉ”muâ†’ÌŒâ†’ 6diÌpilÉ”mu.Fr. diplÃ´me
dipulÃ²mu,diÌpulÉ”muâ†’ÌŒâ†’ 6diÌpilÉ”mu.Fr. diplÃ´me
dire,Direâ†’ÌŒ
dirÉ›kitÉ›ri,dirÉ›kitÉ›riâ†’ÌŒâ†’ 5
dirÃ¨kitÃ¨ri,dirÉ›kitÉ›riâ†’ÌŒâ†’ 5
direyi,Direyiâ†’ÌŒ
diÌri,DiÌriâ†’ÌŒDirisa.IÌdriÌ€sa;Idirisa;DiÌ€riÌ.
diri,DiÌriâ†’ÌŒDirisa.IÌdriÌ€sa;Idirisa;DiÌ€riÌ.
diÌ€riÌ,DiÌ€riÌâ†’ÌŒDirisa.IÌdriÌ€sa;Idirisa;DiÌri.
diÌridara,diÌridaraâ†’ÌŒvt.
diridara,diÌridaraâ†’ÌŒvt.
dirisa,Dirisaâ†’ÌŒIÌdriÌ€sa;Idirisa;DiÌri;DiÌ€riÌ.
diÌ€ro,diÌ€roâ†’ÌŒâ†’ 8
diro,diÌ€roâ†’ÌŒâ†’ 8
diÌ€sa,diÌ€saâ†’ÌŒâ†’ 41
disa,diÌ€saâ†’ÌŒâ†’ 41
diÌ€saÌ,DiÌ€saÌâ†’ÌŒ
diÌ€sakunkurunnin,diÌ€sakunkurunnin( turban morceau [ tÃªte court ] *diminutif )
disakunkurunnin,diÌ€sakunkurunnin( turban morceau [ tÃªte court ] *diminutif )
diÌsi,diÌsiâ†’ÌŒâ†’ 152
disi,diÌsiâ†’ÌŒâ†’ 152
diÌ€si,diÌ€siâ†’ÌŒâ†’ 2
diÌsida,diÌsida( poitrine bouche )
disida,diÌsida( poitrine bouche )
diÌsidimi,diÌsidimi( poitrine souffrance )
disidimi,diÌsidimi( poitrine souffrance )
diÌsifilenkolonin,diÌsifilenkolonin( poitrine calebasse.demi-sphÃ©rique os *diminutif )diÌsifilennin.
disifilenkolonin,diÌsifilenkolonin( poitrine calebasse.demi-sphÃ©rique os *diminutif )diÌsifilennin.
diÌsifilennin,diÌsifilennin( poitrine calebasse.demi-sphÃ©rique *diminutif )Voir entrÃ©e principale :diÌsifilenkolonin.
disifilennin,diÌsifilennin( poitrine calebasse.demi-sphÃ©rique *diminutif )Voir entrÃ©e principale :diÌsifilenkolonin.
diÌsikolo,diÌsikolo( poitrine os )
disikolo,diÌsikolo( poitrine os )
diÌsikun,diÌsikun( poitrine tÃªte )
disikun,diÌsikun( poitrine tÃªte )
diÌsikunkolo,diÌsikunkolo( haut.de.la.poitrine [ poitrine tÃªte ] os )
disikunkolo,diÌsikunkolo( haut.de.la.poitrine [ poitrine tÃªte ] os )
disilame,Disilameâ†’ÌŒ
diÌsirÉ”bana,diÌsirÉ”bana( poitrine dans maladie )
disirÉ”bana,diÌsirÉ”bana( poitrine dans maladie )
disirÃ²bana,diÌsirÉ”bana( poitrine dans maladie )
diÌsirÉ”den,diÌsirÉ”den( poitrine dans enfant )
disirÉ”den,diÌsirÉ”den( poitrine dans enfant )
disirÃ²den,diÌsirÉ”den( poitrine dans enfant )
disitiriki,disitirikiâ†’ÌŒâ†’ 4
diÌso,diÌso( miel maison )
diso,diÌso( miel maison )
diÌsÉ”ngÉ”,diÌsÉ”ngÉ”( miel prix )
disÉ”ngÉ”,diÌsÉ”ngÉ”( miel prix )
disÃ²ngÃ²,diÌsÉ”ngÉ”( miel prix )
diÌtebin,diÌtebin( thÃ©.vert herbe )duÌ€tebin.diÌtebin;biÌndute.
ditebin,diÌtebin( thÃ©.vert herbe )duÌ€tebin.diÌtebin;biÌndute.
diÌwaa,diÌwaa( miel rayon.de.miel )
diwaa,diÌwaa( miel rayon.de.miel )
diwidi,diwidiâ†’ÌŒ
diwisÉ”n,diwisÉ”nâ†’ÌŒVoir entrÃ©e principale :diwizÉ”n.
diwisÃ²n,diwisÉ”nâ†’ÌŒVoir entrÃ©e principale :diwizÉ”n.
diwizÉ”n,diwizÉ”nâ†’ÌŒâ†’ 1
diwizÃ²n,diwizÉ”nâ†’ÌŒâ†’ 1
diÌya,diÌya( agrÃ©able *en verbe dynamique )jaÌ.
diya,diÌya( agrÃ©able *en verbe dynamique )jaÌ.
diÌyabaatÉ”,diÌyabaatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *agent occasionnel *statif )diÌyabagatÉ”.jaÌbaatÉ”;jaÌbagatÉ”.
diyabaatÉ”,diÌyabaatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *agent occasionnel *statif )diÌyabagatÉ”.jaÌbaatÉ”;jaÌbagatÉ”.
diyabaatÃ²,diÌyabaatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *agent occasionnel *statif )diÌyabagatÉ”.jaÌbaatÉ”;jaÌbagatÉ”.
diÌyabagatÉ”,diÌyabagatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *agent occasionnel *statif )diÌyabaatÉ”;jaÌbaatÉ”;jaÌbagatÉ”.
diyabagatÉ”,diÌyabagatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *agent occasionnel *statif )diÌyabaatÉ”;jaÌbaatÉ”;jaÌbagatÉ”.
diyabagatÃ²,diÌyabagatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *agent occasionnel *statif )diÌyabaatÉ”;jaÌbaatÉ”;jaÌbagatÉ”.
diÌyabÉ”,diÌyabÉ”( bon.goÃ»t [ agrÃ©able *en verbe dynamique ] sortir )
diyabÉ”,diÌyabÉ”( bon.goÃ»t [ agrÃ©able *en verbe dynamique ] sortir )
diyabÃ²,diÌyabÉ”( bon.goÃ»t [ agrÃ©able *en verbe dynamique ] sortir )
diÌyagoya,diÌyagoya( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique )vt.diÌyakoya;jaÌkoya;jaÌgoya.
diyagoya,diÌyagoya( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique )vt.diÌyakoya;jaÌkoya;jaÌgoya.
diÌyagoÌ€ya,diÌyagoÌ€ya( bon.goÃ»t [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique )diÌyakoÌ€ya;jaÌkoÌ€ya;jaÌgoÌ€ya.
diÌyagoyabaara,diÌyagoyabaara( de.force [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique ] travail )
diyagoyabaara,diÌyagoyabaara( de.force [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique ] travail )
diÌyagoyafanga,diÌyagoyafanga( de.force [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique ] force )
diyagoyafanga,diÌyagoyafanga( de.force [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique ] force )
diÌyagoyafuru,diÌyagoyafuru( de.force [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique ] mariage )
diyagoyafuru,diÌyagoyafuru( de.force [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique ] mariage )
diÌyakoya,diÌyakoya( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique )vt.diÌyagoya.diÌyakoya;jaÌkoya;jaÌgoya.
diyakoya,diÌyakoya( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique )vt.diÌyagoya.diÌyakoya;jaÌkoya;jaÌgoya.
diÌyakoÌ€ya,diÌyakoÌ€ya( bon.goÃ»t [ agrÃ©able *en verbe dynamique ] dÃ©sagrÃ©able *en verbe dynamique )diÌyagoÌ€ya.diÌyakoÌ€ya;jaÌkoÌ€ya;jaÌgoÌ€ya.
diÌyaÉ²É”gÉ”n,diÌyaÉ²É”gÉ”n( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *partenaire rÃ©ciproque )
diyaÉ²É”gÉ”n,diÌyaÉ²É”gÉ”n( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *partenaire rÃ©ciproque )
diyanyÃ²gÃ²n,diÌyaÉ²É”gÉ”n( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *partenaire rÃ©ciproque )
diÌyanye,diÌyanye( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique )jaÌnye.
diyanye,diÌyanye( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique )jaÌnye.
diÌyanyebaa,diÌyanyebaa( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel )diÌyanyebaga.jaÌnyebaa.
diyanyebaa,diÌyanyebaa( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel )diÌyanyebaga.jaÌnyebaa.
diÌyanyebaatÉ”,diÌyanyebaatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel *statif )diÌyanyebagatÉ”.jaÌnyebaatÉ”.
diyanyebaatÉ”,diÌyanyebaatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel *statif )diÌyanyebagatÉ”.jaÌnyebaatÉ”.
diyanyebaatÃ²,diÌyanyebaatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel *statif )diÌyanyebagatÉ”.jaÌnyebaatÉ”.
diÌyanyebaga,diÌyanyebaga( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel )diÌyanyebaa;jaÌnyebaa.
diyanyebaga,diÌyanyebaga( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel )diÌyanyebaa;jaÌnyebaa.
diÌyanyebagatÉ”,diÌyanyebagatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel *statif )diÌyanyebaatÉ”;jaÌnyebaatÉ”.
diyanyebagatÉ”,diÌyanyebagatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel *statif )diÌyanyebaatÉ”;jaÌnyebaatÉ”.
diyanyebagatÃ²,diÌyanyebagatÉ”( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique *agent occasionnel *statif )diÌyanyebaatÉ”;jaÌnyebaatÉ”.
diÌyanyeko,diÌyanyeko( plaisir [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique ] affaire )jaÌnyeko.
diyanyeko,diÌyanyeko( plaisir [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique ] affaire )jaÌnyeko.
diÌyanyemaa,diÌyanyemaa( plaisir [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique ] homme )diÌyanyemÉ”gÉ”.jaÌnyemÉ”gÉ”;jaÌnyemaa.
diyanyemaa,diÌyanyemaa( plaisir [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique ] homme )diÌyanyemÉ”gÉ”.jaÌnyemÉ”gÉ”;jaÌnyemaa.
diÌyanyemÉ”gÉ”,diÌyanyemÉ”gÉ”( plaisir [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique ] homme )diÌyanyemaa;jaÌnyemÉ”gÉ”;jaÌnyemaa.
diyanyemÉ”gÉ”,diÌyanyemÉ”gÉ”( plaisir [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique ] homme )diÌyanyemaa;jaÌnyemÉ”gÉ”;jaÌnyemaa.
diyanyemÃ²gÃ²,diÌyanyemÉ”gÉ”( plaisir [ rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je *postposition polysÃ©mique ] homme )diÌyanyemaa;jaÌnyemÉ”gÉ”;jaÌnyemaa.
diÌyanyÉ›rÉ›lamaa,diÌyanyÉ›rÉ›lamaa( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je mÃªme Ã  homme )jaÌnyÉ›rÉ›lamaa.
diyanyÉ›rÉ›lamaa,diÌyanyÉ›rÉ›lamaa( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je mÃªme Ã  homme )jaÌnyÉ›rÉ›lamaa.
diyanyÃ¨rÃ¨lamaa,diÌyanyÉ›rÉ›lamaa( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *je mÃªme Ã  homme )jaÌnyÉ›rÉ›lamaa.
diÌyasana,DiÌyasanaâ†’ÌŒJaÌsana.
diyasana,DiÌyasanaâ†’ÌŒJaÌsana.
diÌyatÉ”,diÌyatÉ”â†’ÌŒjaÌtÉ”.jaÌdÉ”;diÌyatÉ”.
diyatÉ”,diÌyatÉ”â†’ÌŒjaÌtÉ”.jaÌdÉ”;diÌyatÉ”.
diyatÃ²,diÌyatÉ”â†’ÌŒjaÌtÉ”.jaÌdÉ”;diÌyatÉ”.
diÌyatÉ”cÉ›,diÌyatÉ”cÉ›( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *statif mÃ¢le )
diyatÉ”cÉ›,diÌyatÉ”cÉ›( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *statif mÃ¢le )
diyatÃ²cÃ¨,diÌyatÉ”cÉ›( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *statif mÃ¢le )
diÌyatÉ”muso,diÌyatÉ”muso( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *statif femme )jaÌtÉ”muso.
diyatÉ”muso,diÌyatÉ”muso( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *statif femme )jaÌtÉ”muso.
diyatÃ²muso,diÌyatÉ”muso( rendre.agrÃ©able [ agrÃ©able *en verbe dynamique ] *statif femme )jaÌtÉ”muso.
diÌ€yeÌ,diÌ€yeÌâ†’ÌŒâ†’ 35
diye,diÌ€yeÌâ†’ÌŒâ†’ 35
diyÉ›lidirini,diyÉ›lidiriniâ†’ÌŒâ†’ 1
diyÃ¨lidirini,diyÉ›lidiriniâ†’ÌŒâ†’ 1
diÌyÉ›n,diÌyÉ›nâ†’ÌŒdiÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
diyÉ›n,diÌyÉ›nâ†’ÌŒdiÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
diyÃ¨n,diÌyÉ›nâ†’ÌŒdiÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
diÌyÉ›nden,diÌyÉ›nden( monde enfant )diÌÉ²É›den.diÌyÉ›nden.
diyÉ›nden,diÌyÉ›nden( monde enfant )diÌÉ²É›den.diÌyÉ›nden.
diyÃ¨nden,diÌyÉ›nden( monde enfant )diÌÉ²É›den.diÌyÉ›nden.
diÌyÉ›ndenya,diÌyÉ›ndenya( bon.vivant [ monde enfant ] *abstractif )diÌÉ²É›denya.diÌyÉ›ndenya.
diyÉ›ndenya,diÌyÉ›ndenya( bon.vivant [ monde enfant ] *abstractif )diÌÉ²É›denya.diÌyÉ›ndenya.
diyÃ¨ndenya,diÌyÉ›ndenya( bon.vivant [ monde enfant ] *abstractif )diÌÉ²É›denya.diÌyÉ›ndenya.
diÌyÉ›nlaban,diÌyÉ›nlaban( monde fin [ *causatif terminer ] )diÌÉ²É›laban.diÌyÉ›nlaban.
diyÉ›nlaban,diÌyÉ›nlaban( monde fin [ *causatif terminer ] )diÌÉ²É›laban.diÌyÉ›nlaban.
diyÃ¨nlaban,diÌyÉ›nlaban( monde fin [ *causatif terminer ] )diÌÉ²É›laban.diÌyÉ›nlaban.
diÌyÉ›nnabÉ”,diÌyÉ›nnabÉ”( monde Ã  sortir )diÌÉ²É›nabÉ”.diÌyÉ›nnabÉ”;jiÌÉ²É›nabÉ”.
diyÉ›nnabÉ”,diÌyÉ›nnabÉ”( monde Ã  sortir )diÌÉ²É›nabÉ”.diÌyÉ›nnabÉ”;jiÌÉ²É›nabÉ”.
diyÃ¨nnabÃ²,diÌyÉ›nnabÉ”( monde Ã  sortir )diÌÉ²É›nabÉ”.diÌyÉ›nnabÉ”;jiÌÉ²É›nabÉ”.
diÌyÉ›nnatigÉ›,diÌyÉ›nnatigÉ›( monde faire.passer [ *causatif couper ] )diÌÉ²É›natigÉ›.diÌÉ²É›latigÉ›;diÌyÉ›nnatigÉ›;jyÉ›ÌnlatigÉ›.
diyÉ›nnatigÉ›,diÌyÉ›nnatigÉ›( monde faire.passer [ *causatif couper ] )diÌÉ²É›natigÉ›.diÌÉ²É›latigÉ›;diÌyÉ›nnatigÉ›;jyÉ›ÌnlatigÉ›.
diyÃ¨nnatigÃ¨,diÌyÉ›nnatigÉ›( monde faire.passer [ *causatif couper ] )diÌÉ²É›natigÉ›.diÌÉ²É›latigÉ›;diÌyÉ›nnatigÉ›;jyÉ›ÌnlatigÉ›.
diÌyÉ›nsosigi,diÌyÉ›nsosigi( monde [ monde maison ] position.assise )diÌÉ²É›sosigi.diÌyÉ›nsosigi.
diyÉ›nsosigi,diÌyÉ›nsosigi( monde [ monde maison ] position.assise )diÌÉ²É›sosigi.diÌyÉ›nsosigi.
diyÃ¨nsosigi,diÌyÉ›nsosigi( monde [ monde maison ] position.assise )diÌÉ²É›sosigi.diÌyÉ›nsosigi.
diÌyÉ›nwuli,diÌyÉ›nwuli( monde se.lever )diÌÉ²É›wuli.diÌyÉ›nwuli.
diyÉ›nwuli,diÌyÉ›nwuli( monde se.lever )diÌÉ²É›wuli.diÌyÉ›nwuli.
diyÃ¨nwuli,diÌyÉ›nwuli( monde se.lever )diÌÉ²É›wuli.diÌyÉ›nwuli.
diyetilikaribamazini,diyetilikaribamaziniâ†’ÌŒâ†’ 11
diyosÉ›zi,diyosÉ›ziâ†’ÌŒ
diyosÃ¨zi,diyosÉ›ziâ†’ÌŒ
dlaÌ,dlaÌâ†’ÌŒâ†’ 1â†’n : 220vt.diÌlan.diÌla;biÌla;dlaÌ;dlaÌn.
dla,dlaÌâ†’ÌŒâ†’ 1â†’n : 220vt.diÌlan.diÌla;biÌla;dlaÌ;dlaÌn.
dlaÌ€,dlaÌ€â†’ÌŒdaÌ€la.biÌ€la;dlaÌ€.
dlaÌn,dlaÌnâ†’ÌŒâ†’n : 220vt.diÌlan.diÌla;biÌla;dlaÌ;dlaÌn.
dlan,dlaÌnâ†’ÌŒâ†’n : 220vt.diÌlan.diÌla;biÌla;dlaÌ;dlaÌn.
dlaÌnnabana,dlaÌnnabana( lit [ poser *instrumental ] Ã  maladie )diÌlannabana.daÌlannabana;dlaÌnnabana.
dlannabana,dlaÌnnabana( lit [ poser *instrumental ] Ã  maladie )diÌlannabana.daÌlannabana;dlaÌnnabana.
dlaÌ€saÉ²É”,dlaÌ€saÉ²É”( lac petit.mil [ mil ] )daÌ€lasaÉ²É”.dlaÌ€saÉ²É”.
dlasaÉ²É”,dlaÌ€saÉ²É”( lac petit.mil [ mil ] )daÌ€lasaÉ²É”.dlaÌ€saÉ²É”.
dlasanyÃ²,dlaÌ€saÉ²É”( lac petit.mil [ mil ] )daÌ€lasaÉ²É”.dlaÌ€saÉ²É”.
dlÉ›ÌdlÉ›dlÉ›,dlÉ›ÌdlÉ›dlÉ›â†’ÌŒdÉ›ÌlÉ›dÉ›lÉ›dÉ›lÉ›.dlÉ›ÌdlÉ›dlÉ›.
dlÉ›dlÉ›dlÉ›,dlÉ›ÌdlÉ›dlÉ›â†’ÌŒdÉ›ÌlÉ›dÉ›lÉ›dÉ›lÉ›.dlÉ›ÌdlÉ›dlÉ›.
dlÃ¨dlÃ¨dlÃ¨,dlÉ›ÌdlÉ›dlÉ›â†’ÌŒdÉ›ÌlÉ›dÉ›lÉ›dÉ›lÉ›.dlÉ›ÌdlÉ›dlÉ›.
dliÌ,dliÌâ†’ÌŒdiÌli.giÌli;biÌli;dliÌ;liÌli.
dli,dliÌâ†’ÌŒdiÌli.giÌli;biÌli;dliÌ;liÌli.
dlÉ”Ì€,dlÉ”Ì€â†’ÌŒdÉ”Ì€lÉ”.duÌ€lÉ”;dlÉ”Ì€.
dlÉ”,dlÉ”Ì€â†’ÌŒdÉ”Ì€lÉ”.duÌ€lÉ”;dlÉ”Ì€.
dlÃ²,dlÉ”Ì€â†’ÌŒdÉ”Ì€lÉ”.duÌ€lÉ”;dlÉ”Ì€.
dlÉ”Ì€bo,dlÉ”Ì€bo( biÃ¨re.de.mil excrÃ©ment )dÉ”Ì€lÉ”bo.duÌ€lÉ”bo;dlÉ”Ì€bo.
dlÉ”bo,dlÉ”Ì€bo( biÃ¨re.de.mil excrÃ©ment )dÉ”Ì€lÉ”bo.duÌ€lÉ”bo;dlÉ”Ì€bo.
dlÃ²bo,dlÉ”Ì€bo( biÃ¨re.de.mil excrÃ©ment )dÉ”Ì€lÉ”bo.duÌ€lÉ”bo;dlÉ”Ì€bo.
dlÉ”Ì€donna,dlÉ”Ì€donna( biÃ¨re.de.mil entrer *agent permanent )dÉ”Ì€lÉ”donna.duÌ€lÉ”donna;dlÉ”Ì€donna.
dlÉ”donna,dlÉ”Ì€donna( biÃ¨re.de.mil entrer *agent permanent )dÉ”Ì€lÉ”donna.duÌ€lÉ”donna;dlÉ”Ì€donna.
dlÃ²donna,dlÉ”Ì€donna( biÃ¨re.de.mil entrer *agent permanent )dÉ”Ì€lÉ”donna.duÌ€lÉ”donna;dlÉ”Ì€donna.
dlÉ”Ì€gÉ›rÉ›n,dlÉ”Ì€gÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dlÉ”gÉ›rÉ›n,dlÉ”Ì€gÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dlÃ²gÃ¨rÃ¨n,dlÉ”Ì€gÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dlÉ”Ì€gwÉ›rÉ›n,dlÉ”Ì€gwÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dlÉ”gwÉ›rÉ›n,dlÉ”Ì€gwÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dlÃ²gwÃ¨rÃ¨n,dlÉ”Ì€gwÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dlÉ”Ì€juru,dlÉ”Ì€juru( biÃ¨re.de.mil corde )dÉ”Ì€lÉ”juru.duÌ€lÉ”juru;dlÉ”Ì€juru.
dlÉ”juru,dlÉ”Ì€juru( biÃ¨re.de.mil corde )dÉ”Ì€lÉ”juru.duÌ€lÉ”juru;dlÉ”Ì€juru.
dlÃ²juru,dlÉ”Ì€juru( biÃ¨re.de.mil corde )dÉ”Ì€lÉ”juru.duÌ€lÉ”juru;dlÉ”Ì€juru.
dlÉ”Ì€kasila,dlÉ”Ì€kasila( biÃ¨re.de.mil pleurer *agent permanent )dÉ”Ì€lÉ”kasila.duÌ€lÉ”kasila;dlÉ”Ì€kasila.
dlÉ”kasila,dlÉ”Ì€kasila( biÃ¨re.de.mil pleurer *agent permanent )dÉ”Ì€lÉ”kasila.duÌ€lÉ”kasila;dlÉ”Ì€kasila.
dlÃ²kasila,dlÉ”Ì€kasila( biÃ¨re.de.mil pleurer *agent permanent )dÉ”Ì€lÉ”kasila.duÌ€lÉ”kasila;dlÉ”Ì€kasila.
dloÌ€ki,dloÌ€kiâ†’ÌŒâ†’ 4duÌ€loki.duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
dloki,dloÌ€kiâ†’ÌŒâ†’ 4duÌ€loki.duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
dlÉ”Ì€ki,dlÉ”Ì€kiâ†’ÌŒduÌ€loki.duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
dlÉ”ki,dlÉ”Ì€kiâ†’ÌŒduÌ€loki.duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
dlÃ²ki,dlÉ”Ì€kiâ†’ÌŒduÌ€loki.duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
dloÌ€koto,dloÌ€kotoâ†’ÌŒduÌ€lokoto.dloÌ€koto.
dlokoto,dloÌ€kotoâ†’ÌŒduÌ€lokoto.dloÌ€koto.
dlÉ”Ì€min,dlÉ”Ì€min( biÃ¨re.de.mil boire )dÉ”Ì€lÉ”min.duÌ€Ì€lÉ”min.
dlÉ”min,dlÉ”Ì€min( biÃ¨re.de.mil boire )dÉ”Ì€lÉ”min.duÌ€Ì€lÉ”min.
dlÃ²min,dlÉ”Ì€min( biÃ¨re.de.mil boire )dÉ”Ì€lÉ”min.duÌ€Ì€lÉ”min.
dlÉ”Ì€minna,dlÉ”Ì€minna( biÃ¨re.de.mil boire *agent permanent )dÉ”Ì€lÉ”minna.duÌ€lÉ”minna;dlÉ”Ì€minna.
dlÉ”minna,dlÉ”Ì€minna( biÃ¨re.de.mil boire *agent permanent )dÉ”Ì€lÉ”minna.duÌ€lÉ”minna;dlÉ”Ì€minna.
dlÃ²minna,dlÉ”Ì€minna( biÃ¨re.de.mil boire *agent permanent )dÉ”Ì€lÉ”minna.duÌ€lÉ”minna;dlÉ”Ì€minna.
dlÉ”Ì€mÉ”É”ni,dlÉ”Ì€mÉ”É”ni( biÃ¨re.de.mil ramollir )dÉ”Ì€lÉ”mÉ”É”ni.duÌ€lÉ”mÉ”É”ni;dlÉ”Ì€mÉ”É”ni.
dlÉ”mÉ”É”ni,dlÉ”Ì€mÉ”É”ni( biÃ¨re.de.mil ramollir )dÉ”Ì€lÉ”mÉ”É”ni.duÌ€lÉ”mÉ”É”ni;dlÉ”Ì€mÉ”É”ni.
dlÃ²mÃ²oni,dlÉ”Ì€mÉ”É”ni( biÃ¨re.de.mil ramollir )dÉ”Ì€lÉ”mÉ”É”ni.duÌ€lÉ”mÉ”É”ni;dlÉ”Ì€mÉ”É”ni.
dloÌn,dloÌnâ†’ÌŒâ†’ 4duÌlon.dloÌn;buÌlon;guÌlon.
dlon,dloÌnâ†’ÌŒâ†’ 4duÌlon.dloÌn;buÌlon;guÌlon.
dlÉ”Ì€tÉ”,dlÉ”Ì€tÉ”( biÃ¨re.de.mil *statif )dÉ”Ì€lÉ”tÉ”.duÌ€lÉ”tÉ”;dlÉ”Ì€tÉ”.
dlÉ”tÉ”,dlÉ”Ì€tÉ”( biÃ¨re.de.mil *statif )dÉ”Ì€lÉ”tÉ”.duÌ€lÉ”tÉ”;dlÉ”Ì€tÉ”.
dlÃ²tÃ²,dlÉ”Ì€tÉ”( biÃ¨re.de.mil *statif )dÉ”Ì€lÉ”tÉ”.duÌ€lÉ”tÉ”;dlÉ”Ì€tÉ”.
dlÉ”Ì€tÉ”ya,dlÉ”Ì€tÉ”ya( ivre [ biÃ¨re.de.mil *statif ] *abstractif )dÉ”Ì€lÉ”tÉ”ya.duÌ€lÉ”tÉ”ya;dlÉ”Ì€tÉ”ya.
dlÉ”tÉ”ya,dlÉ”Ì€tÉ”ya( ivre [ biÃ¨re.de.mil *statif ] *abstractif )dÉ”Ì€lÉ”tÉ”ya.duÌ€lÉ”tÉ”ya;dlÉ”Ì€tÉ”ya.
dlÃ²tÃ²ya,dlÉ”Ì€tÉ”ya( ivre [ biÃ¨re.de.mil *statif ] *abstractif )dÉ”Ì€lÉ”tÉ”ya.duÌ€lÉ”tÉ”ya;dlÉ”Ì€tÉ”ya.
dm,dmâ†’ÌŒâ†’ 18
dnaÌn,dnaÌnâ†’ÌŒduÌnan.dnaÌn.
dnan,dnaÌnâ†’ÌŒduÌnan.dnaÌn.
dnaÌnjigin,dnaÌnjigin( Ã©tranger descendre )vt.duÌnanjigin.dnaÌnjigin.
dnanjigin,dnaÌnjigin( Ã©tranger descendre )vt.duÌnanjigin.dnaÌnjigin.
dnaÌnjiginso,dnaÌnjiginso( accueillir [ Ã©tranger descendre ] maison )duÌnanjiginso.dnaÌnjiginso.
dnanjiginso,dnaÌnjiginso( accueillir [ Ã©tranger descendre ] maison )duÌnanjiginso.dnaÌnjiginso.
dnaÌnkÉ›,dnaÌnkÉ›( Ã©tranger mÃ¢le )duÌnankÉ›.dnaÌnkÉ›.
dnankÉ›,dnaÌnkÉ›( Ã©tranger mÃ¢le )duÌnankÉ›.dnaÌnkÉ›.
dnankÃ¨,dnaÌnkÉ›( Ã©tranger mÃ¢le )duÌnankÉ›.dnaÌnkÉ›.
dnaÌnmuso,dnaÌnmuso( Ã©tranger femme )duÌnanmuso.dnaÌnmuso.
dnanmuso,dnaÌnmuso( Ã©tranger femme )duÌnanmuso.dnaÌnmuso.
dnaÌnnama,dnaÌnnama( Ã©tranger *en tant que )duÌnannama.dnaÌnnama.
dnannama,dnaÌnnama( Ã©tranger *en tant que )duÌnannama.dnaÌnnama.
dnaÌnya,dnaÌnya( Ã©tranger *abstractif )duÌnanya.dnaÌnya.
dnanya,dnaÌnya( Ã©tranger *abstractif )duÌnanya.dnaÌnya.
doÌ,doÌâ†’ÌŒâ†’ 7
do,doÌâ†’ÌŒâ†’ 7
doÌ€,doÌ€â†’ÌŒâ†’ 5883doÌ€n.doÌ€.
dÉ”Ì,DÉ”Ìâ†’ÌŒ
dÉ”,DÉ”Ìâ†’ÌŒ
dÃ²,DÉ”Ìâ†’ÌŒ
dÉ”Ì€,dÉ”Ì€â†’ÌŒâ†’ 2â†’n : 161jÉ”Ì€.dÉ”Ì€.
doboda,Dobodaâ†’ÌŒ
dÉ”ÌbÉ”lan,dÉ”ÌbÉ”lan( certain sortir *instrumental )
dÉ”bÉ”lan,dÉ”ÌbÉ”lan( certain sortir *instrumental )
dÃ²bÃ²lan,dÉ”ÌbÉ”lan( certain sortir *instrumental )
dÉ”ÌbÉ”li,dÉ”ÌbÉ”li( certain sortir *nom d'action )
dÉ”bÉ”li,dÉ”ÌbÉ”li( certain sortir *nom d'action )
dÃ²bÃ²li,dÉ”ÌbÉ”li( certain sortir *nom d'action )
doÌdoÌ€,doÌdoÌ€â†’ÌŒâ†’ 1
dodo,doÌdoÌ€â†’ÌŒâ†’ 1
doÌ€do,doÌ€doâ†’ÌŒ
dÉ”Ì€dÉ”,dÉ”Ì€dÉ”â†’ÌŒâ†’ 2vt.jÉ”Ì€jÉ”.
dÉ”dÉ”,dÉ”Ì€dÉ”â†’ÌŒâ†’ 2vt.jÉ”Ì€jÉ”.
dÃ²dÃ²,dÉ”Ì€dÉ”â†’ÌŒâ†’ 2vt.jÉ”Ì€jÉ”.
dÉ”Ì€dÉ”li,dÉ”Ì€dÉ”li( suivre *nom d'action )jÉ”Ì€jÉ”li.
dÉ”dÉ”li,dÉ”Ì€dÉ”li( suivre *nom d'action )jÉ”Ì€jÉ”li.
dÃ²dÃ²li,dÉ”Ì€dÉ”li( suivre *nom d'action )jÉ”Ì€jÉ”li.
dÉ”Ì€dÉ”lima,dÉ”Ì€dÉ”lima( espionnage [ suivre *nom d'action ] *action orientÃ©e )vt.jÉ”Ì€jÉ”lima.
dÉ”dÉ”lima,dÉ”Ì€dÉ”lima( espionnage [ suivre *nom d'action ] *action orientÃ©e )vt.jÉ”Ì€jÉ”lima.
dÃ²dÃ²lima,dÉ”Ì€dÉ”lima( espionnage [ suivre *nom d'action ] *action orientÃ©e )vt.jÉ”Ì€jÉ”lima.
dÉ”Ìfarankan,dÉ”Ìfarankan( certain ajouter *je sur )
dÉ”farankan,dÉ”Ìfarankan( certain ajouter *je sur )
dÃ²farankan,dÉ”Ìfarankan( certain ajouter *je sur )
dofÉ›n,DofÉ›nâ†’ÌŒ
dofÃ¨n,DofÉ›nâ†’ÌŒ
doÌgi,doÌgiâ†’ÌŒâ†’ 5doÌgin.
dogi,doÌgiâ†’ÌŒâ†’ 5doÌgin.
doÌgidogi,doÌgidogi( tanner tanner )vt.
dogidogi,doÌgidogi( tanner tanner )vt.
doÌgin,doÌginâ†’ÌŒdoÌgi.doÌgin.
dogin,doÌginâ†’ÌŒdoÌgi.doÌgin.
dÉ”gitora,dÉ”gitoraâ†’ÌŒâ†’ 1
dÃ²gitora,dÉ”gitoraâ†’ÌŒâ†’ 1
dogo,Dogoâ†’ÌŒ
doÌ€go,doÌ€goâ†’ÌŒâ†’ 31
dogo,doÌ€goâ†’ÌŒâ†’ 31
dÉ”ÌgÉ”,dÉ”ÌgÉ”â†’ÌŒâ†’ 120lÉ”ÌgÉ”;dwaÌ;jwaÌ.
dÉ”gÉ”,dÉ”ÌgÉ”â†’ÌŒâ†’ 120lÉ”ÌgÉ”;dwaÌ;jwaÌ.
dÃ²gÃ²,dÉ”ÌgÉ”â†’ÌŒâ†’ 120lÉ”ÌgÉ”;dwaÌ;jwaÌ.
doÌ€gobaa,doÌ€gobaa( cacher *agent occasionnel )
dogobaa,doÌ€gobaa( cacher *agent occasionnel )
dogobala,Dogobalaâ†’ÌŒ
dÉ”ÌgÉ”da,dÉ”ÌgÉ”da( marchÃ© poser )
dÉ”gÉ”da,dÉ”ÌgÉ”da( marchÃ© poser )
dÃ²gÃ²da,dÉ”ÌgÉ”da( marchÃ© poser )
dÉ”ÌgÉ”den,dÉ”ÌgÉ”den( marchÃ© enfant )dwaÌden;jwaÌden.
dÉ”gÉ”den,dÉ”ÌgÉ”den( marchÃ© enfant )dwaÌden;jwaÌden.
dÃ²gÃ²den,dÉ”ÌgÉ”den( marchÃ© enfant )dwaÌden;jwaÌden.
doÌgodogo,doÌgodogoâ†’ÌŒâ†’ 9
dogodogo,doÌgodogoâ†’ÌŒâ†’ 9
doÌ€godoÌ€go,doÌ€godoÌ€goâ†’ÌŒ
doÌgodogoÉ²É›,doÌgodogoÉ²É›( coin oeil )
dogodogoÉ²É›,doÌgodogoÉ²É›( coin oeil )
dogodogonyÃ¨,doÌgodogoÉ²É›( coin oeil )
doÌgodogonin,doÌgodogonin( coin *diminutif )
dogodogonin,doÌgodogonin( coin *diminutif )
dÉ”ÌgÉ”dÉ”gÉ”nin,dÉ”ÌgÉ”dÉ”gÉ”nin( Ã©troit Ã©troit *diminutif )dÉ”ÌndÉ”É”nin.
dÉ”gÉ”dÉ”gÉ”nin,dÉ”ÌgÉ”dÉ”gÉ”nin( Ã©troit Ã©troit *diminutif )dÉ”ÌndÉ”É”nin.
dÃ²gÃ²dÃ²gÃ²nin,dÉ”ÌgÉ”dÉ”gÉ”nin( Ã©troit Ã©troit *diminutif )dÉ”ÌndÉ”É”nin.
dÉ”ÌgÉ”dÉ”gÉ”ninfeerela,dÉ”ÌgÉ”dÉ”gÉ”ninfeerela( doucement [ Ã©troit Ã©troit *diminutif ] vendre *agent permanent )
dÉ”gÉ”dÉ”gÉ”ninfeerela,dÉ”ÌgÉ”dÉ”gÉ”ninfeerela( doucement [ Ã©troit Ã©troit *diminutif ] vendre *agent permanent )
dÃ²gÃ²dÃ²gÃ²ninfeerela,dÉ”ÌgÉ”dÉ”gÉ”ninfeerela( doucement [ Ã©troit Ã©troit *diminutif ] vendre *agent permanent )
doÌ€godogoninkuma,doÌ€godogoninkuma( cacher *diminutif parole )
dogodogoninkuma,doÌ€godogoninkuma( cacher *diminutif parole )
dÉ”ÌgÉ”dugu,dÉ”ÌgÉ”dugu( marchÃ© terre )
dÉ”gÉ”dugu,dÉ”ÌgÉ”dugu( marchÃ© terre )
dÃ²gÃ²dugu,dÉ”ÌgÉ”dugu( marchÃ© terre )
dogofiri,Dogofiriâ†’ÌŒ
dÉ”gÉ”firi,DÉ”gÉ”firiâ†’ÌŒâ†’n.prop : 1
dÃ²gÃ²firi,DÉ”gÉ”firiâ†’ÌŒâ†’n.prop : 1
dÉ”ÌgÉ”furancÉ›,dÉ”ÌgÉ”furancÉ›( marchÃ© distance [ distance milieu ] )dwaÌfurancÉ›.
dÉ”gÉ”furancÉ›,dÉ”ÌgÉ”furancÉ›( marchÃ© distance [ distance milieu ] )dwaÌfurancÉ›.
dÃ²gÃ²furancÃ¨,dÉ”ÌgÉ”furancÉ›( marchÃ© distance [ distance milieu ] )dwaÌfurancÉ›.
dÉ”ÌgÉ”jÉ”la,dÉ”ÌgÉ”jÉ”la( marchÃ© dresser *agent permanent )
dÉ”gÉ”jÉ”la,dÉ”ÌgÉ”jÉ”la( marchÃ© dresser *agent permanent )
dÃ²gÃ²jÃ²la,dÉ”ÌgÉ”jÉ”la( marchÃ© dresser *agent permanent )
doÌ€gokatÉ›mÉ›na,doÌ€gokatÉ›mÉ›na( cacher *infinitif passer *agent permanent )
dogokatÉ›mÉ›na,doÌ€gokatÉ›mÉ›na( cacher *infinitif passer *agent permanent )
dogokatÃ¨mÃ¨na,doÌ€gokatÉ›mÉ›na( cacher *infinitif passer *agent permanent )
dÉ”ÌgÉ”kÉ›,dÉ”ÌgÉ”kÉ›( cadet mÃ¢le )dwaÌkÉ›;jwaÌkÉ›.
dÉ”gÉ”kÉ›,dÉ”ÌgÉ”kÉ›( cadet mÃ¢le )dwaÌkÉ›;jwaÌkÉ›.
dÃ²gÃ²kÃ¨,dÉ”ÌgÉ”kÉ›( cadet mÃ¢le )dwaÌkÉ›;jwaÌkÉ›.
dÉ”ÌgÉ”kun,dÉ”ÌgÉ”kun( marchÃ© tÃªte )dwaÌkun;jwaÌkun.
dÉ”gÉ”kun,dÉ”ÌgÉ”kun( marchÃ© tÃªte )dwaÌkun;jwaÌkun.
dÃ²gÃ²kun,dÉ”ÌgÉ”kun( marchÃ© tÃªte )dwaÌkun;jwaÌkun.
dÉ”ÌgÉ”man,dÉ”ÌgÉ”man( Ã©troit *adjectivateur )
dÉ”gÉ”man,dÉ”ÌgÉ”man( Ã©troit *adjectivateur )
dÃ²gÃ²man,dÉ”ÌgÉ”man( Ã©troit *adjectivateur )
dÉ”Ì€gÉ”man,dÉ”Ì€gÉ”manâ†’ÌŒâ†’ 3
dÉ”ÌgÉ”maya,dÉ”ÌgÉ”maya( Ã©troit *action orientÃ©e *abstractif )
dÉ”gÉ”maya,dÉ”ÌgÉ”maya( Ã©troit *action orientÃ©e *abstractif )
dÃ²gÃ²maya,dÉ”ÌgÉ”maya( Ã©troit *action orientÃ©e *abstractif )
dÉ”ÌgÉ”mÉ”,dÉ”ÌgÉ”mÉ”( marchÃ© croissance )
dÉ”gÉ”mÉ”,dÉ”ÌgÉ”mÉ”( marchÃ© croissance )
dÃ²gÃ²mÃ²,dÉ”ÌgÉ”mÉ”( marchÃ© croissance )
dÉ”ÌgÉ”muso,dÉ”ÌgÉ”muso( cadet femme )dwaÌmuso;jwaÌmuso.
dÉ”gÉ”muso,dÉ”ÌgÉ”muso( cadet femme )dwaÌmuso;jwaÌmuso.
dÃ²gÃ²muso,dÉ”ÌgÉ”muso( cadet femme )dwaÌmuso;jwaÌmuso.
dÉ”ÌgÉ”n,dÉ”ÌgÉ”nâ†’ÌŒdÉ”ÌgÉ”.dÉ”ÌgÉ”n;dwaÌ;jwaÌ.
dÉ”gÉ”n,dÉ”ÌgÉ”nâ†’ÌŒdÉ”ÌgÉ”.dÉ”ÌgÉ”n;dwaÌ;jwaÌ.
dÃ²gÃ²n,dÉ”ÌgÉ”nâ†’ÌŒdÉ”ÌgÉ”.dÉ”ÌgÉ”n;dwaÌ;jwaÌ.
dÉ”Ì€gÉ”n,dÉ”Ì€gÉ”nâ†’ÌŒâ†’ 2duÌ€ngÉ”.dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
dÉ”Ì€gÉ”nÉ›,dÉ”Ì€gÉ”nÉ›â†’ÌŒ
dÉ”gÉ”nÉ›,dÉ”Ì€gÉ”nÉ›â†’ÌŒ
dÃ²gÃ²nÃ¨,dÉ”Ì€gÉ”nÉ›â†’ÌŒ
dogonin,Dogoninâ†’ÌŒ
dÉ”ÌgÉ”nin,dÉ”ÌgÉ”nin( cadet *diminutif )dwaÌnin;jwaÌnin.
dÉ”gÉ”nin,dÉ”ÌgÉ”nin( cadet *diminutif )dwaÌnin;jwaÌnin.
dÃ²gÃ²nin,dÉ”ÌgÉ”nin( cadet *diminutif )dwaÌnin;jwaÌnin.
dÉ”ÌgÉ”É²inina,dÉ”ÌgÉ”É²inina( fagot chercher *agent permanent )dwaÌÉ²inina;jwaÌÉ²inina.
dÉ”gÉ”É²inina,dÉ”ÌgÉ”É²inina( fagot chercher *agent permanent )dwaÌÉ²inina;jwaÌÉ²inina.
dÃ²gÃ²nyinina,dÉ”ÌgÉ”É²inina( fagot chercher *agent permanent )dwaÌÉ²inina;jwaÌÉ²inina.
doÌ€gonna,doÌ€gonna( cacher *je Ã  )
dogonna,doÌ€gonna( cacher *je Ã  )
dÉ”Ì€gÉ”nÉ”,dÉ”Ì€gÉ”nÉ”â†’ÌŒâ†’ 20dÉ”Ì€nkÉ”nÉ”.
dÉ”gÉ”nÉ”,dÉ”Ì€gÉ”nÉ”â†’ÌŒâ†’ 20dÉ”Ì€nkÉ”nÉ”.
dÃ²gÃ²nÃ²,dÉ”Ì€gÉ”nÉ”â†’ÌŒâ†’ 20dÉ”Ì€nkÉ”nÉ”.
doÌ€gora,doÌ€goraâ†’ÌŒduÌ€gura.doÌ€gora.
dogora,doÌ€goraâ†’ÌŒduÌ€gura.doÌ€gora.
dÉ”ÌgÉ”siri,dÉ”ÌgÉ”siri( fagot lier )dwaÌsiri;jwaÌsiri.
dÉ”gÉ”siri,dÉ”ÌgÉ”siri( fagot lier )dwaÌsiri;jwaÌsiri.
dÃ²gÃ²siri,dÉ”ÌgÉ”siri( fagot lier )dwaÌsiri;jwaÌsiri.
dÉ”gÉ”sÉ”,dÉ”gÉ”sÉ”â†’ÌŒâ†’ 1
dÃ²gÃ²sÃ²,dÉ”gÉ”sÉ”â†’ÌŒâ†’ 1
dÉ”ÌgÉ”ton,dÉ”ÌgÉ”ton( fagot tas )
dÉ”gÉ”ton,dÉ”ÌgÉ”ton( fagot tas )
dÃ²gÃ²ton,dÉ”ÌgÉ”ton( fagot tas )
dÉ”Ì€gÉ”tÉ”rÉ”,dÉ”Ì€gÉ”tÉ”rÉ”â†’ÌŒâ†’ 384dÉ”Ì€kÉ”tÉ”rÉ”.Fr. docteur
dÉ”gÉ”tÉ”rÉ”,dÉ”Ì€gÉ”tÉ”rÉ”â†’ÌŒâ†’ 384dÉ”Ì€kÉ”tÉ”rÉ”.Fr. docteur
dÃ²gÃ²tÃ²rÃ²,dÉ”Ì€gÉ”tÉ”rÉ”â†’ÌŒâ†’ 384dÉ”Ì€kÉ”tÉ”rÉ”.Fr. docteur
dÉ”Ì€gÉ”tÉ”rÉ”fura,dÉ”Ì€gÉ”tÉ”rÉ”fura( docteur feuille )dÉ”Ì€kÉ”tÉ”rÉ”fura.
dÉ”gÉ”tÉ”rÉ”fura,dÉ”Ì€gÉ”tÉ”rÉ”fura( docteur feuille )dÉ”Ì€kÉ”tÉ”rÉ”fura.
dÃ²gÃ²tÃ²rÃ²fura,dÉ”Ì€gÉ”tÉ”rÉ”fura( docteur feuille )dÉ”Ì€kÉ”tÉ”rÉ”fura.
dÉ”Ì€gÉ”tÉ”rÉ”mobili,dÉ”Ì€gÉ”tÉ”rÉ”mobili( docteur automobile )dÉ”Ì€kÉ”tÉ”rÉ”mobili.
dÉ”gÉ”tÉ”rÉ”mobili,dÉ”Ì€gÉ”tÉ”rÉ”mobili( docteur automobile )dÉ”Ì€kÉ”tÉ”rÉ”mobili.
dÃ²gÃ²tÃ²rÃ²mobili,dÉ”Ì€gÉ”tÉ”rÉ”mobili( docteur automobile )dÉ”Ì€kÉ”tÉ”rÉ”mobili.
dÉ”Ì€gÉ”tÉ”rÉ”muso,dÉ”Ì€gÉ”tÉ”rÉ”muso( docteur fÃ©minin )dÉ”Ì€kÉ”tÉ”rÉ”muso.
dÉ”gÉ”tÉ”rÉ”muso,dÉ”Ì€gÉ”tÉ”rÉ”muso( docteur fÃ©minin )dÉ”Ì€kÉ”tÉ”rÉ”muso.
dÃ²gÃ²tÃ²rÃ²muso,dÉ”Ì€gÉ”tÉ”rÉ”muso( docteur fÃ©minin )dÉ”Ì€kÉ”tÉ”rÉ”muso.
dÉ”Ì€gÉ”tÉ”rÉ”so,dÉ”Ì€gÉ”tÉ”rÉ”so( docteur maison )dÉ”Ì€kÉ”tÉ”rÉ”so.
dÉ”gÉ”tÉ”rÉ”so,dÉ”Ì€gÉ”tÉ”rÉ”so( docteur maison )dÉ”Ì€kÉ”tÉ”rÉ”so.
dÃ²gÃ²tÃ²rÃ²so,dÉ”Ì€gÉ”tÉ”rÉ”so( docteur maison )dÉ”Ì€kÉ”tÉ”rÉ”so.
dÉ”Ì€gÉ”tÉ”rÉ”ya,dÉ”Ì€gÉ”tÉ”rÉ”ya( docteur *abstractif )dÉ”Ì€kÉ”tÉ”rÉ”ya.
dÉ”gÉ”tÉ”rÉ”ya,dÉ”Ì€gÉ”tÉ”rÉ”ya( docteur *abstractif )dÉ”Ì€kÉ”tÉ”rÉ”ya.
dÃ²gÃ²tÃ²rÃ²ya,dÉ”Ì€gÉ”tÉ”rÉ”ya( docteur *abstractif )dÉ”Ì€kÉ”tÉ”rÉ”ya.
doÌ€gotu,doÌ€gotu( cacher touffe )
dogotu,doÌ€gotu( cacher touffe )
dÉ”ÌgÉ”ya,dÉ”ÌgÉ”ya( Ã©troit *en verbe dynamique )dwaÌya;jwaÌya.
dÉ”gÉ”ya,dÉ”ÌgÉ”ya( Ã©troit *en verbe dynamique )dwaÌya;jwaÌya.
dÃ²gÃ²ya,dÉ”ÌgÉ”ya( Ã©troit *en verbe dynamique )dwaÌya;jwaÌya.
dÉ”ÌgÉ”yalenba,dÉ”ÌgÉ”yalenba( amoindrir [ Ã©troit *en verbe dynamique ] *participe rÃ©sultatif *augmentatif )
dÉ”gÉ”yalenba,dÉ”ÌgÉ”yalenba( amoindrir [ Ã©troit *en verbe dynamique ] *participe rÃ©sultatif *augmentatif )
dÃ²gÃ²yalenba,dÉ”ÌgÉ”yalenba( amoindrir [ Ã©troit *en verbe dynamique ] *participe rÃ©sultatif *augmentatif )
dÉ”ÌgÉ”yama,dÉ”ÌgÉ”yama( petitesse [ Ã©troit *en verbe dynamique ] *comme de )dwaÌyama;jwaÌyama.
dÉ”gÉ”yama,dÉ”ÌgÉ”yama( petitesse [ Ã©troit *en verbe dynamique ] *comme de )dwaÌyama;jwaÌyama.
dÃ²gÃ²yama,dÉ”ÌgÉ”yama( petitesse [ Ã©troit *en verbe dynamique ] *comme de )dwaÌyama;jwaÌyama.
doÌ€goyÉ”rÉ”,doÌ€goyÉ”rÉ”( cacher lieu )
dogoyÉ”rÉ”,doÌ€goyÉ”rÉ”( cacher lieu )
dogoyÃ²rÃ²,doÌ€goyÉ”rÉ”( cacher lieu )
doÌ€goyÉ”rÉ”lakaba,doÌ€goyÉ”rÉ”lakaba( parties.gÃ©nitales [ cacher lieu ] Ã  teigne )
dogoyÉ”rÉ”lakaba,doÌ€goyÉ”rÉ”lakaba( parties.gÃ©nitales [ cacher lieu ] Ã  teigne )
dogoyÃ²rÃ²lakaba,doÌ€goyÉ”rÉ”lakaba( parties.gÃ©nitales [ cacher lieu ] Ã  teigne )
doÌ€goyÉ”rÉ”lakuru,doÌ€goyÉ”rÉ”lakuru( cacher lieu Ã  boule )
dogoyÉ”rÉ”lakuru,doÌ€goyÉ”rÉ”lakuru( cacher lieu Ã  boule )
dogoyÃ²rÃ²lakuru,doÌ€goyÉ”rÉ”lakuru( cacher lieu Ã  boule )
dÉ”Ì€jan,dÉ”Ì€jan( station.debout long )jÉ”Ì€jan.dÉ”Ì€jan.
dÉ”jan,dÉ”Ì€jan( station.debout long )jÉ”Ì€jan.dÉ”Ì€jan.
dÃ²jan,dÉ”Ì€jan( station.debout long )jÉ”Ì€jan.dÉ”Ì€jan.
dÉ”kala,DÉ”kalaâ†’ÌŒ
dÃ²kala,DÉ”kalaâ†’ÌŒ
dÉ”ÌkÉ›bali,dÉ”ÌkÉ›bali( certain faire PTCP.NEG )
dÉ”kÉ›bali,dÉ”ÌkÉ›bali( certain faire PTCP.NEG )
dÃ²kÃ¨bali,dÉ”ÌkÉ›bali( certain faire PTCP.NEG )
dÉ”ÌkÉ›la,dÉ”ÌkÉ›la( certain faire *agent permanent )
dÉ”kÉ›la,dÉ”ÌkÉ›la( certain faire *agent permanent )
dÃ²kÃ¨la,dÉ”ÌkÉ›la( certain faire *agent permanent )
dÉ”kisisikilini,dÉ”kisisikiliniâ†’ÌŒâ†’ 21
dÃ²kisisikilini,dÉ”kisisikiliniâ†’ÌŒâ†’ 21
dÉ”kitora,dÉ”kitoraâ†’ÌŒ
dÃ²kitora,dÉ”kitoraâ†’ÌŒ
dÉ”Ì€kÉ”tÉ”rÉ”,dÉ”Ì€kÉ”tÉ”rÉ”â†’ÌŒâ†’ 32dÉ”Ì€gÉ”tÉ”rÉ”.dÉ”Ì€kÉ”tÉ”rÉ”.Fr. docteur
dÉ”kÉ”tÉ”rÉ”,dÉ”Ì€kÉ”tÉ”rÉ”â†’ÌŒâ†’ 32dÉ”Ì€gÉ”tÉ”rÉ”.dÉ”Ì€kÉ”tÉ”rÉ”.Fr. docteur
dÃ²kÃ²tÃ²rÃ²,dÉ”Ì€kÉ”tÉ”rÉ”â†’ÌŒâ†’ 32dÉ”Ì€gÉ”tÉ”rÉ”.dÉ”Ì€kÉ”tÉ”rÉ”.Fr. docteur
dÉ”Ì€kÉ”tÉ”rÉ”fura,dÉ”Ì€kÉ”tÉ”rÉ”fura( docteur feuille )dÉ”Ì€gÉ”tÉ”rÉ”fura.dÉ”Ì€kÉ”tÉ”rÉ”fura.
dÉ”kÉ”tÉ”rÉ”fura,dÉ”Ì€kÉ”tÉ”rÉ”fura( docteur feuille )dÉ”Ì€gÉ”tÉ”rÉ”fura.dÉ”Ì€kÉ”tÉ”rÉ”fura.
dÃ²kÃ²tÃ²rÃ²fura,dÉ”Ì€kÉ”tÉ”rÉ”fura( docteur feuille )dÉ”Ì€gÉ”tÉ”rÉ”fura.dÉ”Ì€kÉ”tÉ”rÉ”fura.
dÉ”Ì€kÉ”tÉ”rÉ”mobili,dÉ”Ì€kÉ”tÉ”rÉ”mobili( docteur automobile )dÉ”Ì€gÉ”tÉ”rÉ”mobili.dÉ”Ì€kÉ”tÉ”rÉ”mobili.
dÉ”kÉ”tÉ”rÉ”mobili,dÉ”Ì€kÉ”tÉ”rÉ”mobili( docteur automobile )dÉ”Ì€gÉ”tÉ”rÉ”mobili.dÉ”Ì€kÉ”tÉ”rÉ”mobili.
dÃ²kÃ²tÃ²rÃ²mobili,dÉ”Ì€kÉ”tÉ”rÉ”mobili( docteur automobile )dÉ”Ì€gÉ”tÉ”rÉ”mobili.dÉ”Ì€kÉ”tÉ”rÉ”mobili.
dÉ”Ì€kÉ”tÉ”rÉ”muso,dÉ”Ì€kÉ”tÉ”rÉ”muso( docteur fÃ©minin )dÉ”Ì€gÉ”tÉ”rÉ”muso.dÉ”Ì€kÉ”tÉ”rÉ”muso.
dÉ”kÉ”tÉ”rÉ”muso,dÉ”Ì€kÉ”tÉ”rÉ”muso( docteur fÃ©minin )dÉ”Ì€gÉ”tÉ”rÉ”muso.dÉ”Ì€kÉ”tÉ”rÉ”muso.
dÃ²kÃ²tÃ²rÃ²muso,dÉ”Ì€kÉ”tÉ”rÉ”muso( docteur fÃ©minin )dÉ”Ì€gÉ”tÉ”rÉ”muso.dÉ”Ì€kÉ”tÉ”rÉ”muso.
dÉ”Ì€kÉ”tÉ”rÉ”so,dÉ”Ì€kÉ”tÉ”rÉ”so( docteur maison )dÉ”Ì€gÉ”tÉ”rÉ”so.dÉ”Ì€kÉ”tÉ”rÉ”so.
dÉ”kÉ”tÉ”rÉ”so,dÉ”Ì€kÉ”tÉ”rÉ”so( docteur maison )dÉ”Ì€gÉ”tÉ”rÉ”so.dÉ”Ì€kÉ”tÉ”rÉ”so.
dÃ²kÃ²tÃ²rÃ²so,dÉ”Ì€kÉ”tÉ”rÉ”so( docteur maison )dÉ”Ì€gÉ”tÉ”rÉ”so.dÉ”Ì€kÉ”tÉ”rÉ”so.
dÉ”Ì€kÉ”tÉ”rÉ”ya,dÉ”Ì€kÉ”tÉ”rÉ”ya( docteur *abstractif )dÉ”Ì€gÉ”tÉ”rÉ”ya.dÉ”Ì€kÉ”tÉ”rÉ”ya.
dÉ”kÉ”tÉ”rÉ”ya,dÉ”Ì€kÉ”tÉ”rÉ”ya( docteur *abstractif )dÉ”Ì€gÉ”tÉ”rÉ”ya.dÉ”Ì€kÉ”tÉ”rÉ”ya.
dÃ²kÃ²tÃ²rÃ²ya,dÉ”Ì€kÉ”tÉ”rÉ”ya( docteur *abstractif )dÉ”Ì€gÉ”tÉ”rÉ”ya.dÉ”Ì€kÉ”tÉ”rÉ”ya.
doÌla,doÌlaâ†’ÌŒâ†’ 2ndoÌla;dÉ”ÌlÉ›.
dola,doÌlaâ†’ÌŒâ†’ 2ndoÌla;dÉ”ÌlÉ›.
doÌ€laji,doÌ€laji( eau )loÌ€laji.doÌ€laji.
dolaji,doÌ€laji( eau )loÌ€laji.doÌ€laji.
dÉ”Ìlakelen,dÉ”Ìlakelen( certain Ã  un )
dÉ”lakelen,dÉ”Ìlakelen( certain Ã  un )
dÃ²lakelen,dÉ”Ìlakelen( certain Ã  un )
dolari,dolariâ†’ÌŒâ†’ 9dolariwari;dÉ”lari;dÉ”lariwari.
dÉ”lari,dÉ”lariâ†’ÌŒdolari.dolariwari;dÉ”lari;dÉ”lariwari.
dÃ²lari,dÉ”lariâ†’ÌŒdolari.dolariwari;dÉ”lari;dÉ”lariwari.
dolariwari,dolariwari( dollar argent )dolari.dÉ”lari;dÉ”lariwari.
dÉ”lariwari,dÉ”lariwariâ†’ÌŒdolari.dolariwari;dÉ”lari;dÉ”lariwari.
dÃ²lariwari,dÉ”lariwariâ†’ÌŒdolari.dolariwari;dÉ”lari;dÉ”lariwari.
dÉ”ÌlÉ›,dÉ”ÌlÉ›â†’ÌŒâ†’ 1doÌla.ndoÌla;dÉ”ÌlÉ›.
dÉ”lÉ›,dÉ”ÌlÉ›â†’ÌŒâ†’ 1doÌla.ndoÌla;dÉ”ÌlÉ›.
dÃ²lÃ¨,dÉ”ÌlÉ›â†’ÌŒâ†’ 1doÌla.ndoÌla;dÉ”ÌlÉ›.
doÌlen,doÌlenâ†’ÌŒâ†’ 3doÌolen.ndoÌolen;ndoÌlen;dÉ”Ìlen.
dolen,doÌlenâ†’ÌŒâ†’ 3doÌolen.ndoÌolen;ndoÌlen;dÉ”Ìlen.
dÉ”Ìlen,dÉ”Ìlenâ†’ÌŒdoÌolen.doÌlen;ndoÌolen;ndoÌlen;dÉ”Ìlen.
dÉ”len,dÉ”Ìlenâ†’ÌŒdoÌolen.doÌlen;ndoÌolen;ndoÌlen;dÉ”Ìlen.
dÃ²len,dÉ”Ìlenâ†’ÌŒdoÌolen.doÌlen;ndoÌolen;ndoÌlen;dÉ”Ìlen.
dÉ”Ì€len,dÉ”Ì€lenâ†’ÌŒjÉ”Ì€len.lÉ”Ì€len.
doÌlendala,doÌlendala( hameÃ§on poser *agent permanent )
dolendala,doÌlendala( hameÃ§on poser *agent permanent )
doÌlenjuru,doÌlenjuru( hameÃ§on corde )
dolenjuru,doÌlenjuru( hameÃ§on corde )
doÌlenkisÉ›,doÌlenkisÉ›( hameÃ§on grain )
dolenkisÉ›,doÌlenkisÉ›( hameÃ§on grain )
dolenkisÃ¨,doÌlenkisÉ›( hameÃ§on grain )
doÌlentulo,doÌlentulo( hameÃ§on oreille )
dolentulo,doÌlentulo( hameÃ§on oreille )
doÌli,doÌliâ†’ÌŒ
doli,doÌliâ†’ÌŒ
dolo,Doloâ†’ÌŒ
doÌ€lo,doÌ€loâ†’ÌŒâ†’ 28doÌ€olo.
dolo,doÌ€loâ†’ÌŒâ†’ 28doÌ€olo.
dÉ”Ì€lÉ”,dÉ”Ì€lÉ”â†’ÌŒâ†’ 309duÌ€lÉ”;dlÉ”Ì€.
dÉ”lÉ”,dÉ”Ì€lÉ”â†’ÌŒâ†’ 309duÌ€lÉ”;dlÉ”Ì€.
dÃ²lÃ²,dÉ”Ì€lÉ”â†’ÌŒâ†’ 309duÌ€lÉ”;dlÉ”Ì€.
dÉ”Ì€lÉ”bo,dÉ”Ì€lÉ”bo( biÃ¨re.de.mil excrÃ©ment )duÌ€lÉ”bo;dlÉ”Ì€bo.
dÉ”lÉ”bo,dÉ”Ì€lÉ”bo( biÃ¨re.de.mil excrÃ©ment )duÌ€lÉ”bo;dlÉ”Ì€bo.
dÃ²lÃ²bo,dÉ”Ì€lÉ”bo( biÃ¨re.de.mil excrÃ©ment )duÌ€lÉ”bo;dlÉ”Ì€bo.
dÉ”Ì€lÉ”donna,dÉ”Ì€lÉ”donna( biÃ¨re.de.mil entrer *agent permanent )duÌ€lÉ”donna;dlÉ”Ì€donna.
dÉ”lÉ”donna,dÉ”Ì€lÉ”donna( biÃ¨re.de.mil entrer *agent permanent )duÌ€lÉ”donna;dlÉ”Ì€donna.
dÃ²lÃ²donna,dÉ”Ì€lÉ”donna( biÃ¨re.de.mil entrer *agent permanent )duÌ€lÉ”donna;dlÉ”Ì€donna.
dÉ”Ì€lÉ”gÉ›rÉ›n,dÉ”Ì€lÉ”gÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dÉ”lÉ”gÉ›rÉ›n,dÉ”Ì€lÉ”gÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dÃ²lÃ²gÃ¨rÃ¨n,dÉ”Ì€lÉ”gÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dÉ”Ì€lÉ”gwÉ›rÉ›n,dÉ”Ì€lÉ”gwÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dÉ”lÉ”gwÉ›rÉ›n,dÉ”Ì€lÉ”gwÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dÃ²lÃ²gwÃ¨rÃ¨n,dÉ”Ì€lÉ”gwÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dÉ”Ì€lÉ”juru,dÉ”Ì€lÉ”juru( biÃ¨re.de.mil corde )duÌ€lÉ”juru;dlÉ”Ì€juru.
dÉ”lÉ”juru,dÉ”Ì€lÉ”juru( biÃ¨re.de.mil corde )duÌ€lÉ”juru;dlÉ”Ì€juru.
dÃ²lÃ²juru,dÉ”Ì€lÉ”juru( biÃ¨re.de.mil corde )duÌ€lÉ”juru;dlÉ”Ì€juru.
dÉ”Ì€lÉ”kasila,dÉ”Ì€lÉ”kasila( biÃ¨re.de.mil pleurer *agent permanent )duÌ€lÉ”kasila;dlÉ”Ì€kasila.
dÉ”lÉ”kasila,dÉ”Ì€lÉ”kasila( biÃ¨re.de.mil pleurer *agent permanent )duÌ€lÉ”kasila;dlÉ”Ì€kasila.
dÃ²lÃ²kasila,dÉ”Ì€lÉ”kasila( biÃ¨re.de.mil pleurer *agent permanent )duÌ€lÉ”kasila;dlÉ”Ì€kasila.
dÉ”Ì€lÉ”ki,dÉ”Ì€lÉ”kiâ†’ÌŒâ†’ 11duÌ€loki.duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
dÉ”lÉ”ki,dÉ”Ì€lÉ”kiâ†’ÌŒâ†’ 11duÌ€loki.duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
dÃ²lÃ²ki,dÉ”Ì€lÉ”kiâ†’ÌŒâ†’ 11duÌ€loki.duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
doÌ€lokoto,doÌ€lokotoâ†’ÌŒduÌ€lokoto.dloÌ€koto;boÌ€lokoto.
dolokoto,doÌ€lokotoâ†’ÌŒduÌ€lokoto.dloÌ€koto;boÌ€lokoto.
dÉ”Ì€lÉ”min,dÉ”Ì€lÉ”min( biÃ¨re.de.mil boire )duÌ€Ì€lÉ”min;dlÉ”Ì€min.
dÉ”lÉ”min,dÉ”Ì€lÉ”min( biÃ¨re.de.mil boire )duÌ€Ì€lÉ”min;dlÉ”Ì€min.
dÃ²lÃ²min,dÉ”Ì€lÉ”min( biÃ¨re.de.mil boire )duÌ€Ì€lÉ”min;dlÉ”Ì€min.
dÉ”Ì€lÉ”minbana,dÉ”Ì€lÉ”minbana( consommation.d'alcool [ biÃ¨re.de.mil boire ] maladie )
dÉ”lÉ”minbana,dÉ”Ì€lÉ”minbana( consommation.d'alcool [ biÃ¨re.de.mil boire ] maladie )
dÃ²lÃ²minbana,dÉ”Ì€lÉ”minbana( consommation.d'alcool [ biÃ¨re.de.mil boire ] maladie )
dÉ”Ì€lÉ”minna,dÉ”Ì€lÉ”minna( biÃ¨re.de.mil boire *agent permanent )duÌ€lÉ”minna;dlÉ”Ì€minna.
dÉ”lÉ”minna,dÉ”Ì€lÉ”minna( biÃ¨re.de.mil boire *agent permanent )duÌ€lÉ”minna;dlÉ”Ì€minna.
dÃ²lÃ²minna,dÉ”Ì€lÉ”minna( biÃ¨re.de.mil boire *agent permanent )duÌ€lÉ”minna;dlÉ”Ì€minna.
dÉ”Ì€lÉ”mÉ”É”ni,dÉ”Ì€lÉ”mÉ”É”ni( biÃ¨re.de.mil ramollir )duÌ€lÉ”mÉ”É”ni;dlÉ”Ì€mÉ”É”ni.
dÉ”lÉ”mÉ”É”ni,dÉ”Ì€lÉ”mÉ”É”ni( biÃ¨re.de.mil ramollir )duÌ€lÉ”mÉ”É”ni;dlÉ”Ì€mÉ”É”ni.
dÃ²lÃ²mÃ²oni,dÉ”Ì€lÉ”mÉ”É”ni( biÃ¨re.de.mil ramollir )duÌ€lÉ”mÉ”É”ni;dlÉ”Ì€mÉ”É”ni.
doÌlon,doÌlonâ†’ÌŒvt.
dolon,doÌlonâ†’ÌŒvt.
doÌloo,doÌlooâ†’ÌŒdoÌo.
doloo,doÌlooâ†’ÌŒdoÌo.
dÉ”Ì€lÉ”tigÉ›la,dÉ”Ì€lÉ”tigÉ›la( biÃ¨re.de.mil couper *agent permanent )
dÉ”lÉ”tigÉ›la,dÉ”Ì€lÉ”tigÉ›la( biÃ¨re.de.mil couper *agent permanent )
dÃ²lÃ²tigÃ¨la,dÉ”Ì€lÉ”tigÉ›la( biÃ¨re.de.mil couper *agent permanent )
dÉ”Ì€lÉ”tÉ”,dÉ”Ì€lÉ”tÉ”( biÃ¨re.de.mil *statif )duÌ€lÉ”tÉ”;dlÉ”Ì€tÉ”.
dÉ”lÉ”tÉ”,dÉ”Ì€lÉ”tÉ”( biÃ¨re.de.mil *statif )duÌ€lÉ”tÉ”;dlÉ”Ì€tÉ”.
dÃ²lÃ²tÃ²,dÉ”Ì€lÉ”tÉ”( biÃ¨re.de.mil *statif )duÌ€lÉ”tÉ”;dlÉ”Ì€tÉ”.
dÉ”Ì€lÉ”tÉ”ya,dÉ”Ì€lÉ”tÉ”ya( ivre [ biÃ¨re.de.mil *statif ] *abstractif )duÌ€lÉ”tÉ”ya;dlÉ”Ì€tÉ”ya.
dÉ”lÉ”tÉ”ya,dÉ”Ì€lÉ”tÉ”ya( ivre [ biÃ¨re.de.mil *statif ] *abstractif )duÌ€lÉ”tÉ”ya;dlÉ”Ì€tÉ”ya.
dÃ²lÃ²tÃ²ya,dÉ”Ì€lÉ”tÉ”ya( ivre [ biÃ¨re.de.mil *statif ] *abstractif )duÌ€lÉ”tÉ”ya;dlÉ”Ì€tÉ”ya.
doÌma,doÌmaâ†’ÌŒâ†’ 26
doma,doÌmaâ†’ÌŒâ†’ 26
doÌmaya,doÌmaya( devin *abstractif )
domaya,doÌmaya( devin *abstractif )
dÉ”ÌmÉ›É›,dÉ”ÌmÉ›É›â†’ÌŒâ†’ 2
dÉ”mÉ›É›,dÉ”ÌmÉ›É›â†’ÌŒâ†’ 2
dÃ²mÃ¨e,dÉ”ÌmÉ›É›â†’ÌŒâ†’ 2
domÉ›ni,domÉ›niâ†’ÌŒ
domÃ¨ni,domÉ›niâ†’ÌŒ
doÌ€midomi,doÌ€midomiâ†’ÌŒâ†’ 1
domidomi,doÌ€midomiâ†’ÌŒâ†’ 1
dominiki,Dominikiâ†’ÌŒ
doÌn,doÌnâ†’ÌŒâ†’ 3110
don,doÌnâ†’ÌŒâ†’ 3110
doÌ€n,doÌ€nâ†’ÌŒâ†’ 4508â†’n : 7â†’v-v : 4
dÉ”Ìn,dÉ”Ìnâ†’ÌŒ
dÉ”n,dÉ”Ìnâ†’ÌŒ
dÃ²n,dÉ”Ìnâ†’ÌŒ
dÉ”Ì€n,dÉ”Ì€nâ†’ÌŒâ†’ 42
donali,Donaliâ†’ÌŒ
donba,Donbaâ†’ÌŒ
doÌnba,doÌnba( jour *augmentatif )
donba,doÌnba( jour *augmentatif )
dÉ”Ì€nba,dÉ”Ì€nba( danse *augmentatif )
dÉ”nba,dÉ”Ì€nba( danse *augmentatif )
dÃ²nba,dÉ”Ì€nba( danse *augmentatif )
dÉ”Ìnbaa,dÉ”Ìnbaa( connaÃ®tre *agent occasionnel )Voir entrÃ©e principale :dÉ”Ìnbaga.
dÉ”nbaa,dÉ”Ìnbaa( connaÃ®tre *agent occasionnel )Voir entrÃ©e principale :dÉ”Ìnbaga.
dÃ²nbaa,dÉ”Ìnbaa( connaÃ®tre *agent occasionnel )Voir entrÃ©e principale :dÉ”Ìnbaga.
dÉ”Ìnbaga,dÉ”Ìnbaga( connaÃ®tre *agent occasionnel )dÉ”Ìnbaa.
dÉ”nbaga,dÉ”Ìnbaga( connaÃ®tre *agent occasionnel )dÉ”Ìnbaa.
dÃ²nbaga,dÉ”Ìnbaga( connaÃ®tre *agent occasionnel )dÉ”Ìnbaa.
dÉ”Ìnbagalafili,dÉ”Ìnbagalafili( qui.connaÃ®t [ connaÃ®tre *agent occasionnel ] tromper [ *causatif jeter ] )
dÉ”nbagalafili,dÉ”Ìnbagalafili( qui.connaÃ®t [ connaÃ®tre *agent occasionnel ] tromper [ *causatif jeter ] )
dÃ²nbagalafili,dÉ”Ìnbagalafili( qui.connaÃ®t [ connaÃ®tre *agent occasionnel ] tromper [ *causatif jeter ] )
doÌ€nbali,doÌ€nbali( entrer PTCP.NEG )
donbali,doÌ€nbali( entrer PTCP.NEG )
dÉ”Ìnbaliya,dÉ”Ìnbaliya( connaÃ®tre PTCP.NEG *abstractif )
dÉ”nbaliya,dÉ”Ìnbaliya( connaÃ®tre PTCP.NEG *abstractif )
dÃ²nbaliya,dÉ”Ìnbaliya( connaÃ®tre PTCP.NEG *abstractif )
dÉ”Ì€nbamakÉ”nÉ”,dÉ”Ì€nbamakÉ”nÉ”( danse *augmentatif *connecteur attendre )
dÉ”nbamakÉ”nÉ”,dÉ”Ì€nbamakÉ”nÉ”( danse *augmentatif *connecteur attendre )
dÃ²nbamakÃ²nÃ²,dÉ”Ì€nbamakÉ”nÉ”( danse *augmentatif *connecteur attendre )
dÉ”nbila,DÉ”nbilaâ†’ÌŒ
dÃ²nbila,DÉ”nbilaâ†’ÌŒ
doÌ€nbolo,doÌ€nbolo( entrer bras )
donbolo,doÌ€nbolo( entrer bras )
doÌ€nda,doÌ€nda( entrer bouche )
donda,doÌ€nda( entrer bouche )
doÌ€ndala,doÌ€ndala( entrer bouche Ã  )
dondala,doÌ€ndala( entrer bouche Ã  )
doÌ€ndaladen,doÌ€ndaladen( profit [ entrer bouche Ã  ] enfant )
dondaladen,doÌ€ndaladen( profit [ entrer bouche Ã  ] enfant )
doÌ€ndalali,doÌ€ndalali( profit [ entrer bouche Ã  ] *nom d'action )
dondalali,doÌ€ndalali( profit [ entrer bouche Ã  ] *nom d'action )
doÌ€ndalama,doÌ€ndalama( profit [ entrer bouche Ã  ] *comme de )
dondalama,doÌ€ndalama( profit [ entrer bouche Ã  ] *comme de )
doÌ€ndo,doÌ€ndoâ†’ÌŒvt.
dondo,doÌ€ndoâ†’ÌŒvt.
doÌ€ndoÌ€,doÌ€ndoÌ€â†’ÌŒâ†’ 1doÌ€ndoÌ€n.doÌ€ndoÌ€.
doÌndoli,doÌndoliâ†’ÌŒ
dondoli,doÌndoliâ†’ÌŒ
doÌ€ndoÌ€li,doÌ€ndoÌ€li
doÌ€ndon,doÌ€ndonâ†’ÌŒdoÌ€non.doÌ€ndon;doÌ€no.
dondon,doÌ€ndonâ†’ÌŒdoÌ€non.doÌ€ndon;doÌ€no.
doÌ€ndoÌ€n,doÌ€ndoÌ€nâ†’ÌŒâ†’ 1doÌ€ndoÌ€.
doÌndonnin,doÌndonninâ†’ÌŒ
dondonnin,doÌndonninâ†’ÌŒ
dÉ”ÌndÉ”É”nin,dÉ”ÌndÉ”É”nin( Ã©troit Ã©troit *diminutif )dÉ”ÌgÉ”dÉ”gÉ”nin.dÉ”ÌndÉ”É”nin.
dÉ”ndÉ”É”nin,dÉ”ÌndÉ”É”nin( Ã©troit Ã©troit *diminutif )dÉ”ÌgÉ”dÉ”gÉ”nin.dÉ”ÌndÉ”É”nin.
dÃ²ndÃ²onin,dÉ”ÌndÉ”É”nin( Ã©troit Ã©troit *diminutif )dÉ”ÌgÉ”dÉ”gÉ”nin.dÉ”ÌndÉ”É”nin.
dÉ”Ì€ndÉ”rÉ”nin,dÉ”Ì€ndÉ”rÉ”ninâ†’ÌŒâ†’ 3
dÉ”ndÉ”rÉ”nin,dÉ”Ì€ndÉ”rÉ”ninâ†’ÌŒâ†’ 3
dÃ²ndÃ²rÃ²nin,dÉ”Ì€ndÉ”rÉ”ninâ†’ÌŒâ†’ 3
dÉ”Ìndugu,dÉ”Ìndugu( connaÃ®tre terre )
dÉ”ndugu,dÉ”Ìndugu( connaÃ®tre terre )
dÃ²ndugu,dÉ”Ìndugu( connaÃ®tre terre )
doÌ€nfÉ›n,doÌ€nfÉ›n( entrer chose )
donfÉ›n,doÌ€nfÉ›n( entrer chose )
donfÃ¨n,doÌ€nfÉ›n( entrer chose )
dÉ”Ì€nfÉ›n,dÉ”Ì€nfÉ›n( danse chose )
dÉ”nfÉ›n,dÉ”Ì€nfÉ›n( danse chose )
dÃ²nfÃ¨n,dÉ”Ì€nfÉ›n( danse chose )
doÌ€nfini,doÌ€nfini( entrer tissu )doÌ€nfinin.
donfini,doÌ€nfini( entrer tissu )doÌ€nfinin.
doÌ€nfinin,doÌ€nfinin( entrer tissu )doÌ€nfini.doÌ€nfinin.
donfinin,doÌ€nfinin( entrer tissu )doÌ€nfini.doÌ€nfinin.
doÌ€ngari,doÌ€ngariâ†’ÌŒdÉ”Ì€nkÉ”ri.dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
dongari,doÌ€ngariâ†’ÌŒdÉ”Ì€nkÉ”ri.dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
dÉ”Ì€ngari,dÉ”Ì€ngariâ†’ÌŒdÉ”Ì€nkÉ”ri.dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
dÉ”ngari,dÉ”Ì€ngariâ†’ÌŒdÉ”Ì€nkÉ”ri.dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
dÃ²ngari,dÉ”Ì€ngariâ†’ÌŒdÉ”Ì€nkÉ”ri.dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
doÌngoÌ€,doÌngoÌ€( jour ce )doÌnkoÌ€;doÌnwoÌ€.
dongo,doÌngoÌ€( jour ce )doÌnkoÌ€;doÌnwoÌ€.
dÉ”Ì€ngÉ”,dÉ”Ì€ngÉ”â†’ÌŒâ†’ 3duÌ€ngÉ”.dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
dÉ”ngÉ”,dÉ”Ì€ngÉ”â†’ÌŒâ†’ 3duÌ€ngÉ”.dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
dÃ²ngÃ²,dÉ”Ì€ngÉ”â†’ÌŒâ†’ 3duÌ€ngÉ”.dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
dÉ”Ì€ngÉ”li,dÉ”Ì€ngÉ”liâ†’ÌŒdÉ”Ì€ngÉ”ri.
dÉ”ngÉ”li,dÉ”Ì€ngÉ”liâ†’ÌŒdÉ”Ì€ngÉ”ri.
dÃ²ngÃ²li,dÉ”Ì€ngÉ”liâ†’ÌŒdÉ”Ì€ngÉ”ri.
dÉ”Ì€ngÉ”n,dÉ”Ì€ngÉ”nâ†’ÌŒduÌ€ngÉ”.dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
dÉ”ngÉ”n,dÉ”Ì€ngÉ”nâ†’ÌŒduÌ€ngÉ”.dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
dÃ²ngÃ²n,dÉ”Ì€ngÉ”nâ†’ÌŒduÌ€ngÉ”.dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
dÉ”Ì€ngÉ”na,dÉ”Ì€ngÉ”na( dÃ©sir *mental1 )duÌ€ngÉ”na.dÉ”Ì€ngÉ”na.
dÉ”ngÉ”na,dÉ”Ì€ngÉ”na( dÃ©sir *mental1 )duÌ€ngÉ”na.dÉ”Ì€ngÉ”na.
dÃ²ngÃ²na,dÉ”Ì€ngÉ”na( dÃ©sir *mental1 )duÌ€ngÉ”na.dÉ”Ì€ngÉ”na.
dÉ”Ì€ngÉ”ri,dÉ”Ì€ngÉ”riâ†’ÌŒVoir entrÃ©e principale :dÉ”Ì€ngÉ”li.
dÉ”ngÉ”ri,dÉ”Ì€ngÉ”riâ†’ÌŒVoir entrÃ©e principale :dÉ”Ì€ngÉ”li.
dÃ²ngÃ²ri,dÉ”Ì€ngÉ”riâ†’ÌŒVoir entrÃ©e principale :dÉ”Ì€ngÉ”li.
doÌ€ni,doÌ€niâ†’ÌŒâ†’ 155
doni,doÌ€niâ†’ÌŒâ†’ 155
doÌ€nibatamobili,doÌ€nibatamobili( charge *augmentatif prendre automobile )
donibatamobili,doÌ€nibatamobili( charge *augmentatif prendre automobile )
doÌ€nifÉ›n,doÌ€nifÉ›n( charge chose )
donifÉ›n,doÌ€nifÉ›n( charge chose )
donifÃ¨n,doÌ€nifÉ›n( charge chose )
doÌ€nikala,doÌ€nikalaâ†’ÌŒduÌ€nun-kaÌ€la.duÌ€nunkaÌ€la;duÌ€nukaÌ€lan;duÌ€nunkaÌ€lan.
donikala,doÌ€nikalaâ†’ÌŒduÌ€nun-kaÌ€la.duÌ€nunkaÌ€la;duÌ€nukaÌ€lan;duÌ€nunkaÌ€lan.
doÌ€nita,doÌ€nita( charge prendre )
donita,doÌ€nita( charge prendre )
doÌ€nitabagan,doÌ€nitabagan( transport [ charge prendre ] bÃªte )
donitabagan,doÌ€nitabagan( transport [ charge prendre ] bÃªte )
doÌ€nitala,doÌ€nitala( charge prendre *agent permanent )
donitala,doÌ€nitala( charge prendre *agent permanent )
doÌ€nitalan,doÌ€nitalan( charge prendre *instrumental )
donitalan,doÌ€nitalan( charge prendre *instrumental )
doÌnjan,doÌnjan( jour long )
donjan,doÌnjan( jour long )
doÌnjatelan,doÌnjatelan( jour compter *instrumental )doÌnjatilan.
donjatelan,doÌnjatelan( jour compter *instrumental )doÌnjatilan.
doÌnjatilan,doÌnjatilan( jour compter *instrumental )doÌnjatelan.doÌnjatilan.
donjatilan,doÌnjatilan( jour compter *instrumental )doÌnjatelan.doÌnjatilan.
dÉ”Ì€nka,dÉ”Ì€nkaâ†’ÌŒâ†’ 2dÉ”Ì€nkan.
dÉ”nka,dÉ”Ì€nkaâ†’ÌŒâ†’ 2dÉ”Ì€nkan.
dÃ²nka,dÉ”Ì€nkaâ†’ÌŒâ†’ 2dÉ”Ì€nkan.
doÌ€nkabÉ”,doÌ€nkabÉ”( entrer *infinitif sortir )doÌ€n-kaÌ€-bÉ”Ì.
donkabÉ”,doÌ€nkabÉ”( entrer *infinitif sortir )doÌ€n-kaÌ€-bÉ”Ì.
donkabÃ²,doÌ€nkabÉ”( entrer *infinitif sortir )doÌ€n-kaÌ€-bÉ”Ì.
doÌ€n-kaÌ€-bÉ”Ì,doÌ€n-kaÌ€-bÉ”Ì( entrer *infinitif sortir )doÌ€nkabÉ”.doÌ€n-kaÌ€-bÉ”Ì.
don-ka-bÉ”,doÌ€n-kaÌ€-bÉ”Ì( entrer *infinitif sortir )doÌ€nkabÉ”.doÌ€n-kaÌ€-bÉ”Ì.
don-ka-bÃ²,doÌ€n-kaÌ€-bÉ”Ì( entrer *infinitif sortir )doÌ€nkabÉ”.doÌ€n-kaÌ€-bÉ”Ì.
doÌ€nkafilÉ›,doÌ€nkafilÉ›( entrer *infinitif regarder )doÌ€n-kaÌ€-fiÌlÉ›.
donkafilÉ›,doÌ€nkafilÉ›( entrer *infinitif regarder )doÌ€n-kaÌ€-fiÌlÉ›.
donkafilÃ¨,doÌ€nkafilÉ›( entrer *infinitif regarder )doÌ€n-kaÌ€-fiÌlÉ›.
doÌ€n-kaÌ€-fiÌlÉ›,doÌ€n-kaÌ€-fiÌlÉ›( entrer *infinitif regarder )doÌ€nkafilÉ›.doÌ€n-kaÌ€-fiÌlÉ›.
don-ka-filÉ›,doÌ€n-kaÌ€-fiÌlÉ›( entrer *infinitif regarder )doÌ€nkafilÉ›.doÌ€n-kaÌ€-fiÌlÉ›.
don-ka-filÃ¨,doÌ€n-kaÌ€-fiÌlÉ›( entrer *infinitif regarder )doÌ€nkafilÉ›.doÌ€n-kaÌ€-fiÌlÉ›.
dÉ”Ìnkalakari,dÉ”Ìnkalakariâ†’ÌŒ
dÉ”nkalakari,dÉ”Ìnkalakariâ†’ÌŒ
dÃ²nkalakari,dÉ”Ìnkalakariâ†’ÌŒ
doÌ€nkan,doÌ€nkan( entrer cou )
donkan,doÌ€nkan( entrer cou )
dÉ”Ì€nkan,dÉ”Ì€nkanâ†’ÌŒâ†’ 2Voir entrÃ©e principale :dÉ”Ì€nka.
dÉ”nkan,dÉ”Ì€nkanâ†’ÌŒâ†’ 2Voir entrÃ©e principale :dÉ”Ì€nka.
dÃ²nkan,dÉ”Ì€nkanâ†’ÌŒâ†’ 2Voir entrÃ©e principale :dÉ”Ì€nka.
doÌ€nkari,doÌ€nkariâ†’ÌŒâ†’ 4dÉ”Ì€nkÉ”ri.dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
donkari,doÌ€nkariâ†’ÌŒâ†’ 4dÉ”Ì€nkÉ”ri.dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
dÉ”Ì€nkari,dÉ”Ì€nkariâ†’ÌŒdÉ”Ì€nkÉ”ri.dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
dÉ”nkari,dÉ”Ì€nkariâ†’ÌŒdÉ”Ì€nkÉ”ri.dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
dÃ²nkari,dÉ”Ì€nkariâ†’ÌŒdÉ”Ì€nkÉ”ri.dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
doÌ€nkatÉ›mÉ›,doÌ€nkatÉ›mÉ›( entrer *infinitif passer )doÌ€n-kaÌ-tÉ›Ì€mÉ›.
donkatÉ›mÉ›,doÌ€nkatÉ›mÉ›( entrer *infinitif passer )doÌ€n-kaÌ-tÉ›Ì€mÉ›.
donkatÃ¨mÃ¨,doÌ€nkatÉ›mÉ›( entrer *infinitif passer )doÌ€n-kaÌ-tÉ›Ì€mÉ›.
doÌ€n-kaÌ-tÉ›Ì€mÉ›,doÌ€n-kaÌ-tÉ›Ì€mÉ›( entrer *infinitif passer )doÌ€nkatÉ›mÉ›.doÌ€n-kaÌ-tÉ›Ì€mÉ›.
don-ka-tÉ›mÉ›,doÌ€n-kaÌ-tÉ›Ì€mÉ›( entrer *infinitif passer )doÌ€nkatÉ›mÉ›.doÌ€n-kaÌ-tÉ›Ì€mÉ›.
don-ka-tÃ¨mÃ¨,doÌ€n-kaÌ-tÉ›Ì€mÉ›( entrer *infinitif passer )doÌ€nkatÉ›mÉ›.doÌ€n-kaÌ-tÉ›Ì€mÉ›.
dÉ”Ì€nkÉ›la,dÉ”Ì€nkÉ›la( danse faire *agent permanent )
dÉ”nkÉ›la,dÉ”Ì€nkÉ›la( danse faire *agent permanent )
dÃ²nkÃ¨la,dÉ”Ì€nkÉ›la( danse faire *agent permanent )
doÌnkibaro,doÌnkibaro( jour nouvelle )doÌnkibaru.doÌnkibaro.
donkibaro,doÌnkibaro( jour nouvelle )doÌnkibaru.doÌnkibaro.
doÌnkibarobÉ”la,doÌnkibarobÉ”la( information.du.jour [ jour nouvelle ] sortir *agent permanent )doÌnkibarubÉ”la.doÌnkibarobÉ”la.
donkibarobÉ”la,doÌnkibarobÉ”la( information.du.jour [ jour nouvelle ] sortir *agent permanent )doÌnkibarubÉ”la.doÌnkibarobÉ”la.
donkibarobÃ²la,doÌnkibarobÉ”la( information.du.jour [ jour nouvelle ] sortir *agent permanent )doÌnkibarubÉ”la.doÌnkibarobÉ”la.
doÌnkibaru,doÌnkibaru( jour nouvelle )doÌnkibaro.
donkibaru,doÌnkibaru( jour nouvelle )doÌnkibaro.
doÌnkibarubÉ”la,doÌnkibarubÉ”la( information.du.jour [ jour nouvelle ] sortir *agent permanent )doÌnkibarobÉ”la.
donkibarubÉ”la,doÌnkibarubÉ”la( information.du.jour [ jour nouvelle ] sortir *agent permanent )doÌnkibarobÉ”la.
donkibarubÃ²la,doÌnkibarubÉ”la( information.du.jour [ jour nouvelle ] sortir *agent permanent )doÌnkibarobÉ”la.
dÉ”Ì€nkili,dÉ”Ì€nkili( danse appeler )
dÉ”nkili,dÉ”Ì€nkili( danse appeler )
dÃ²nkili,dÉ”Ì€nkili( danse appeler )
dÉ”Ì€nkilidakÉ”nÉ”,dÉ”Ì€nkilidakÉ”nÉ”( chant [ danse appeler ] oiseau )
dÉ”nkilidakÉ”nÉ”,dÉ”Ì€nkilidakÉ”nÉ”( chant [ danse appeler ] oiseau )
dÃ²nkilidakÃ²nÃ²,dÉ”Ì€nkilidakÉ”nÉ”( chant [ danse appeler ] oiseau )
dÉ”Ì€nkilidala,dÉ”Ì€nkilidala( chant [ danse appeler ] poser *agent permanent )
dÉ”nkilidala,dÉ”Ì€nkilidala( chant [ danse appeler ] poser *agent permanent )
dÃ²nkilidala,dÉ”Ì€nkilidala( chant [ danse appeler ] poser *agent permanent )
doÌnkoÌ€,doÌnkoÌ€( jour ce )doÌngoÌ€.doÌnwoÌ€.
donko,doÌnkoÌ€( jour ce )doÌngoÌ€.doÌnwoÌ€.
dÉ”Ìnko,dÉ”Ìnko( connaissance affaire )
dÉ”nko,dÉ”Ìnko( connaissance affaire )
dÃ²nko,dÉ”Ìnko( connaissance affaire )
doÌ€nkÉ”nÉ”,doÌ€nkÉ”nÉ”( entrer *je dans )doÌ€nnkÉ”nÉ”.doÌ€nkÉ”nÉ”.
donkÉ”nÉ”,doÌ€nkÉ”nÉ”( entrer *je dans )doÌ€nnkÉ”nÉ”.doÌ€nkÉ”nÉ”.
donkÃ²nÃ²,doÌ€nkÉ”nÉ”( entrer *je dans )doÌ€nnkÉ”nÉ”.doÌ€nkÉ”nÉ”.
dÉ”Ì€nkÉ”nÉ”,dÉ”Ì€nkÉ”nÉ”â†’ÌŒdÉ”Ì€gÉ”nÉ”.dÉ”Ì€nkÉ”nÉ”.
dÉ”nkÉ”nÉ”,dÉ”Ì€nkÉ”nÉ”â†’ÌŒdÉ”Ì€gÉ”nÉ”.dÉ”Ì€nkÉ”nÉ”.
dÃ²nkÃ²nÃ²,dÉ”Ì€nkÉ”nÉ”â†’ÌŒdÉ”Ì€gÉ”nÉ”.dÉ”Ì€nkÉ”nÉ”.
dÉ”Ì€nkÉ”ri,dÉ”Ì€nkÉ”riâ†’ÌŒâ†’ 2dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
dÉ”nkÉ”ri,dÉ”Ì€nkÉ”riâ†’ÌŒâ†’ 2dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
dÃ²nkÃ²ri,dÉ”Ì€nkÉ”riâ†’ÌŒâ†’ 2dÉ”Ì€nkari;dÉ”Ì€ngÉ”ri;doÌ€nkari;doÌ€ngari;dÉ”Ì€ngari.
doÌ€nkun,doÌ€nkun( entrer tÃªte )
donkun,doÌ€nkun( entrer tÃªte )
doÌnkunbÉ›n,doÌnkunbÉ›n( jour rencontre-accueil [ tÃªte accord ] )
donkunbÉ›n,doÌnkunbÉ›n( jour rencontre-accueil [ tÃªte accord ] )
donkunbÃ¨n,doÌnkunbÉ›n( jour rencontre-accueil [ tÃªte accord ] )
dÉ”Ìnmaa,dÉ”Ìnmaa( connaÃ®tre homme )Voir entrÃ©e principale :dÉ”ÌnmÉ”gÉ”.
dÉ”nmaa,dÉ”Ìnmaa( connaÃ®tre homme )Voir entrÃ©e principale :dÉ”ÌnmÉ”gÉ”.
dÃ²nmaa,dÉ”Ìnmaa( connaÃ®tre homme )Voir entrÃ©e principale :dÉ”ÌnmÉ”gÉ”.
doÌnmafila,doÌnmafila( jour *Ã  deux )doÌnmafla.
donmafila,doÌnmafila( jour *Ã  deux )doÌnmafla.
doÌnmafla,doÌnmafla( jour *Ã  deux )doÌnmafila.doÌnmafla.
donmafla,doÌnmafla( jour *Ã  deux )doÌnmafila.doÌnmafla.
doÌnmakÉ”nÉ”,doÌnmakÉ”nÉ”( jour attendre [ *connecteur attendre ] )
donmakÉ”nÉ”,doÌnmakÉ”nÉ”( jour attendre [ *connecteur attendre ] )
donmakÃ²nÃ²,doÌnmakÉ”nÉ”( jour attendre [ *connecteur attendre ] )
dÉ”ÌnmÉ”gÉ”,dÉ”ÌnmÉ”gÉ”( connaÃ®tre homme )dÉ”Ìnmaa.
dÉ”nmÉ”gÉ”,dÉ”ÌnmÉ”gÉ”( connaÃ®tre homme )dÉ”Ìnmaa.
dÃ²nmÃ²gÃ²,dÉ”ÌnmÉ”gÉ”( connaÃ®tre homme )dÉ”Ìnmaa.
dÉ”Ìnnakari,dÉ”Ìnnakari( connaissance rendre.inefficace [ *causatif casser ] )vt.
dÉ”nnakari,dÉ”Ìnnakari( connaissance rendre.inefficace [ *causatif casser ] )vt.
dÃ²nnakari,dÉ”Ìnnakari( connaissance rendre.inefficace [ *causatif casser ] )vt.
doÌnnatÉ›mÉ›,doÌnnatÉ›mÉ›( jour faire.passer [ *causatif passer ] )
donnatÉ›mÉ›,doÌnnatÉ›mÉ›( jour faire.passer [ *causatif passer ] )
donnatÃ¨mÃ¨,doÌnnatÉ›mÉ›( jour faire.passer [ *causatif passer ] )
doÌ€nnbolo,doÌ€nnbolo( entrer *je bras )
donnbolo,doÌ€nnbolo( entrer *je bras )
dÉ”Ìnni,dÉ”Ìnni( connaÃ®tre *nom d'action )
dÉ”nni,dÉ”Ìnni( connaÃ®tre *nom d'action )
dÃ²nni,dÉ”Ìnni( connaÃ®tre *nom d'action )
dÉ”Ìnnibaa,dÉ”Ìnnibaa( connaÃ®tre *nom d'action *agent occasionnel )Voir entrÃ©e principale :dÉ”Ìnnibaga.
dÉ”nnibaa,dÉ”Ìnnibaa( connaÃ®tre *nom d'action *agent occasionnel )Voir entrÃ©e principale :dÉ”Ìnnibaga.
dÃ²nnibaa,dÉ”Ìnnibaa( connaÃ®tre *nom d'action *agent occasionnel )Voir entrÃ©e principale :dÉ”Ìnnibaga.
dÉ”Ìnnibaga,dÉ”Ìnnibaga( connaÃ®tre *nom d'action *agent occasionnel )dÉ”Ìnnibaa.
dÉ”nnibaga,dÉ”Ìnnibaga( connaÃ®tre *nom d'action *agent occasionnel )dÉ”Ìnnibaa.
dÃ²nnibaga,dÉ”Ìnnibaga( connaÃ®tre *nom d'action *agent occasionnel )dÉ”Ìnnibaa.
dÉ”ÌnnikÉ›la,dÉ”ÌnnikÉ›la( science [ connaÃ®tre *nom d'action ] faire *agent permanent )
dÉ”nnikÉ›la,dÉ”ÌnnikÉ›la( science [ connaÃ®tre *nom d'action ] faire *agent permanent )
dÃ²nnikÃ¨la,dÉ”ÌnnikÉ›la( science [ connaÃ®tre *nom d'action ] faire *agent permanent )
dÉ”Ìnniya,dÉ”Ìnniya( science [ connaÃ®tre *nom d'action ] *abstractif )
dÉ”nniya,dÉ”Ìnniya( science [ connaÃ®tre *nom d'action ] *abstractif )
dÃ²nniya,dÉ”Ìnniya( science [ connaÃ®tre *nom d'action ] *abstractif )
doÌ€nnkÉ”nÉ”,doÌ€nnkÉ”nÉ”( entrer *je dans )doÌ€nkÉ”nÉ”.
donnkÉ”nÉ”,doÌ€nnkÉ”nÉ”( entrer *je dans )doÌ€nkÉ”nÉ”.
donnkÃ²nÃ²,doÌ€nnkÉ”nÉ”( entrer *je dans )doÌ€nkÉ”nÉ”.
doÌ€nnÌkuÌ€nnabaÌ€na,doÌ€nnÌkuÌ€nnabaÌ€na( entrer *je tÃªte Ã  maladie )
donnkunnabana,doÌ€nnÌkuÌ€nnabaÌ€na( entrer *je tÃªte Ã  maladie )
doÌ€no,doÌ€noâ†’ÌŒâ†’ 32doÌ€non.doÌ€ndon;doÌ€no.
dono,doÌ€noâ†’ÌŒâ†’ 32doÌ€non.doÌ€ndon;doÌ€no.
dÉ”ÌnÉ”,dÉ”ÌnÉ”â†’ÌŒâ†’ 4
dÉ”nÉ”,dÉ”ÌnÉ”â†’ÌŒâ†’ 4
dÃ²nÃ²,dÉ”ÌnÉ”â†’ÌŒâ†’ 4
doÌ€nobugun,doÌ€nobugun( coq se.blottir )doÌ€nonbugun.doÌ€nobugun.
donobugun,doÌ€nobugun( coq se.blottir )doÌ€nonbugun.doÌ€nobugun.
doÌ€nokÉ”rÉ”,doÌ€nokÉ”rÉ”( coq mÃ¢le.adulte )doÌ€nonkÉ”rÉ”.doÌ€nokÉ”rÉ”.
donokÉ”rÉ”,doÌ€nokÉ”rÉ”( coq mÃ¢le.adulte )doÌ€nonkÉ”rÉ”.doÌ€nokÉ”rÉ”.
donokÃ²rÃ²,doÌ€nokÉ”rÉ”( coq mÃ¢le.adulte )doÌ€nonkÉ”rÉ”.doÌ€nokÉ”rÉ”.
doÌ€non,doÌ€nonâ†’ÌŒâ†’ 32doÌ€ndon;doÌ€no.
donon,doÌ€nonâ†’ÌŒâ†’ 32doÌ€ndon;doÌ€no.
doÌ€nonbugun,doÌ€nonbugun( coq se.blottir )doÌ€nobugun.
dononbugun,doÌ€nonbugun( coq se.blottir )doÌ€nobugun.
dÉ”Ì€nÉ”nkÉ”n,dÉ”Ì€nÉ”nkÉ”nâ†’ÌŒtÉ”Ì€nÉ”nkÉ”.ntÉ”Ì€nÉ”nkÉ”;dÉ”Ì€nÉ”nkÉ”n;tÉ”Ì€nÉ”gÉ”;tÉ”Ì€rÉ”ngÉ”.
dÉ”nÉ”nkÉ”n,dÉ”Ì€nÉ”nkÉ”nâ†’ÌŒtÉ”Ì€nÉ”nkÉ”.ntÉ”Ì€nÉ”nkÉ”;dÉ”Ì€nÉ”nkÉ”n;tÉ”Ì€nÉ”gÉ”;tÉ”Ì€rÉ”ngÉ”.
dÃ²nÃ²nkÃ²n,dÉ”Ì€nÉ”nkÉ”nâ†’ÌŒtÉ”Ì€nÉ”nkÉ”.ntÉ”Ì€nÉ”nkÉ”;dÉ”Ì€nÉ”nkÉ”n;tÉ”Ì€nÉ”gÉ”;tÉ”Ì€rÉ”ngÉ”.
doÌ€nonkÉ”rÉ”,doÌ€nonkÉ”rÉ”( coq mÃ¢le.adulte )doÌ€nokÉ”rÉ”.
dononkÉ”rÉ”,doÌ€nonkÉ”rÉ”( coq mÃ¢le.adulte )doÌ€nokÉ”rÉ”.
dononkÃ²rÃ²,doÌ€nonkÉ”rÉ”( coq mÃ¢le.adulte )doÌ€nokÉ”rÉ”.
doÌ€nontuÌ€lu,doÌ€nontuÌ€lu( coq huppe )doÌ€notuÌ€lu.
donontulu,doÌ€nontuÌ€lu( coq huppe )doÌ€notuÌ€lu.
doÌ€nonwalan,doÌ€nonwalan( coq moyen )doÌ€nowalan.
dononwalan,doÌ€nonwalan( coq moyen )doÌ€nowalan.
doÌ€notuÌ€lu,doÌ€notuÌ€lu( coq huppe )doÌ€nontuÌ€lu.doÌ€notuÌ€lu.
donotulu,doÌ€notuÌ€lu( coq huppe )doÌ€nontuÌ€lu.doÌ€notuÌ€lu.
doÌ€nowalan,doÌ€nowalan( coq moyen )doÌ€nonwalan.doÌ€nowalan.
donowalan,doÌ€nowalan( coq moyen )doÌ€nonwalan.doÌ€nowalan.
doÌnse,doÌnse( jour arrivÃ©e )
donse,doÌnse( jour arrivÃ©e )
doÌ€nsÉ›,doÌ€nsÉ›( entrer poule )doÌ€nshÉ›.doÌ€nsyÉ›.
donsÉ›,doÌ€nsÉ›( entrer poule )doÌ€nshÉ›.doÌ€nsyÉ›.
donsÃ¨,doÌ€nsÉ›( entrer poule )doÌ€nshÉ›.doÌ€nsyÉ›.
dÉ”Ì€nsen,dÉ”Ì€nsen( danse jambe )
dÉ”nsen,dÉ”Ì€nsen( danse jambe )
dÃ²nsen,dÉ”Ì€nsen( danse jambe )
doÌ€nshÉ›,doÌ€nshÉ›( entrer poule )doÌ€nsÉ›;doÌ€nsyÉ›.
donshÉ›,doÌ€nshÉ›( entrer poule )doÌ€nsÉ›;doÌ€nsyÉ›.
donshÃ¨,doÌ€nshÉ›( entrer poule )doÌ€nsÉ›;doÌ€nsyÉ›.
doÌ€nso,doÌ€nsoâ†’ÌŒâ†’ 303
donso,doÌ€nsoâ†’ÌŒâ†’ 303
doÌ€nsoden,doÌ€nsoden( chasseur enfant )
donsoden,doÌ€nsoden( chasseur enfant )
doÌ€nsofÉ”li,doÌ€nsofÉ”li( chasseur action.de.dire [ dire *nom d'action ] )
donsofÉ”li,doÌ€nsofÉ”li( chasseur action.de.dire [ dire *nom d'action ] )
donsofÃ²li,doÌ€nsofÉ”li( chasseur action.de.dire [ dire *nom d'action ] )
donsogo,Donsogoâ†’ÌŒKeyita.Voir entrÃ©e principale :Dansoko.Dansogo;Dansoko.(AncÃªtre - Jatra Dansongo.)
doÌ€nsojeli,doÌ€nsojeli( chasseur griot )
donsojeli,doÌ€nsojeli( chasseur griot )
doÌ€nso-kaÌ-weÌele,doÌ€nso-kaÌ-weÌele( chasseur *possessif appeler )doÌ€nsoÌ‚-k'aÌn-weÌleÌ.
donso-ka-weele,doÌ€nso-kaÌ-weÌele( chasseur *possessif appeler )doÌ€nsoÌ‚-k'aÌn-weÌleÌ.
doÌ€nsokÉ›,doÌ€nsokÉ›( chasseur mÃ¢le )
donsokÉ›,doÌ€nsokÉ›( chasseur mÃ¢le )
donsokÃ¨,doÌ€nsokÉ›( chasseur mÃ¢le )
doÌ€nsoÌ‚-k'aÌn-weÌleÌ,doÌ€nsoÌ‚-k'aÌn-weÌleÌ( chasseur *subjonctif *nous appeler )Voir entrÃ©e principale :doÌ€nso-kaÌ-weÌele.
donso-k'an-wele,doÌ€nsoÌ‚-k'aÌn-weÌleÌ( chasseur *subjonctif *nous appeler )Voir entrÃ©e principale :doÌ€nso-kaÌ-weÌele.
doÌ€nsonkÉ”ni,doÌ€nsonkÉ”ni( chasseur guitare-harpe )
donsonkÉ”ni,doÌ€nsonkÉ”ni( chasseur guitare-harpe )
donsonkÃ²ni,doÌ€nsonkÉ”ni( chasseur guitare-harpe )
doÌ€nsotÉ”n,doÌ€nsotÉ”n( chasseur sociÃ©tÃ© )
donsotÉ”n,doÌ€nsotÉ”n( chasseur sociÃ©tÃ© )
donsotÃ²n,doÌ€nsotÉ”n( chasseur sociÃ©tÃ© )
doÌ€nsoya,doÌ€nsoya( chasseur *abstractif )
donsoya,doÌ€nsoya( chasseur *abstractif )
doÌ€nsyÉ›,doÌ€nsyÉ›( entrer poule )doÌ€nshÉ›.doÌ€nsÉ›;doÌ€nsyÉ›.
donsyÉ›,doÌ€nsyÉ›( entrer poule )doÌ€nshÉ›.doÌ€nsÉ›;doÌ€nsyÉ›.
donsyÃ¨,doÌ€nsyÉ›( entrer poule )doÌ€nshÉ›.doÌ€nsÉ›;doÌ€nsyÉ›.
dÉ”Ìnta,dÉ”Ìnta( connaÃ®tre *participe potentiel )
dÉ”nta,dÉ”Ìnta( connaÃ®tre *participe potentiel )
dÃ²nta,dÉ”Ìnta( connaÃ®tre *participe potentiel )
doÌntÉ›mÉ›,doÌntÉ›mÉ›( jour passer )
dontÉ›mÉ›,doÌntÉ›mÉ›( jour passer )
dontÃ¨mÃ¨,doÌntÉ›mÉ›( jour passer )
doÌnwoÌ€,doÌnwoÌ€( jour ce )doÌngoÌ€.doÌnkoÌ€.
donwo,doÌnwoÌ€( jour ce )doÌngoÌ€.doÌnkoÌ€.
dÉ”ÌnyÉ”rÉ”,dÉ”ÌnyÉ”rÉ”( connaÃ®tre lieu )
dÉ”nyÉ”rÉ”,dÉ”ÌnyÉ”rÉ”( connaÃ®tre lieu )
dÃ²nyÃ²rÃ²,dÉ”ÌnyÉ”rÉ”( connaÃ®tre lieu )
doÌo,doÌoâ†’ÌŒVoir entrÃ©e principale :doÌloo.
doo,doÌoâ†’ÌŒVoir entrÃ©e principale :doÌloo.
doÌolen,doÌolenâ†’ÌŒâ†’ 1doÌlen;ndoÌolen;ndoÌlen;dÉ”Ìlen.
doolen,doÌolenâ†’ÌŒâ†’ 1doÌlen;ndoÌolen;ndoÌlen;dÉ”Ìlen.
doÌoli,doÌoliâ†’ÌŒ
dooli,doÌoliâ†’ÌŒ
doÌolo,doÌoloâ†’ÌŒvi.doÌ€olo.
doolo,doÌoloâ†’ÌŒvi.doÌ€olo.
doÌ€olo,doÌ€oloâ†’ÌŒâ†’ 12Voir entrÃ©e principale :doÌ€lo.
dÉ”ÌÉ”ni,dÉ”ÌÉ”niâ†’ÌŒâ†’ 320dÉ”ÌÉ”nin.dÉ”ÌÉ”ni.
dÉ”É”ni,dÉ”ÌÉ”niâ†’ÌŒâ†’ 320dÉ”ÌÉ”nin.dÉ”ÌÉ”ni.
dÃ²oni,dÉ”ÌÉ”niâ†’ÌŒâ†’ 320dÉ”ÌÉ”nin.dÉ”ÌÉ”ni.
dÉ”ÌÉ”nin,dÉ”ÌÉ”ninâ†’ÌŒâ†’ 322dÉ”ÌÉ”ni.
dÉ”É”nin,dÉ”ÌÉ”ninâ†’ÌŒâ†’ 322dÉ”ÌÉ”ni.
dÃ²onin,dÉ”ÌÉ”ninâ†’ÌŒâ†’ 322dÉ”ÌÉ”ni.
dÉ”ÌÉ”nindÉ”É”nin,dÉ”ÌÉ”nindÉ”É”nin( un.peu un.peu )
dÉ”É”nindÉ”É”nin,dÉ”ÌÉ”nindÉ”É”nin( un.peu un.peu )
dÃ²onindÃ²onin,dÉ”ÌÉ”nindÉ”É”nin( un.peu un.peu )
dÉ”Ì€É”ntin,dÉ”Ì€É”ntinâ†’ÌŒ
dÉ”É”ntin,dÉ”Ì€É”ntinâ†’ÌŒ
dÃ²ontin,dÉ”Ì€É”ntinâ†’ÌŒ
dopamini,dopaminiâ†’ÌŒ
doÌra,doÌraâ†’ÌŒâ†’ 2
dora,doÌraâ†’ÌŒâ†’ 2
doÌradoradora,doÌradoradoraâ†’ÌŒ
doradoradora,doÌradoradoraâ†’ÌŒ
dÉ”ribugu,DÉ”ribuguâ†’ÌŒ
dÃ²ribugu,DÉ”ribuguâ†’ÌŒ
dorizini,doriziniâ†’ÌŒVoir entrÃ©e principale :orizini.
doÌro,doÌroâ†’ÌŒntoÌ€ro.
doro,doÌroâ†’ÌŒntoÌ€ro.
doÌrobara,doÌrobara( bourses calebasse )
dorobara,doÌrobara( bourses calebasse )
doÌrodoro,doÌrodoroâ†’ÌŒ
dorodoro,doÌrodoroâ†’ÌŒ
doÌroga,doÌrogaâ†’ÌŒâ†’ 2â†’n : 25vt.doÌroko.doÌrogo;doÌroga.
doroga,doÌrogaâ†’ÌŒâ†’ 2â†’n : 25vt.doÌroko.doÌrogo;doÌroga.
doÌrogo,doÌrogoâ†’ÌŒvi.
dorogo,doÌrogoâ†’ÌŒvi.
doÌrogolen,doÌrogolen( serrer *participe rÃ©sultatif )
dorogolen,doÌrogolen( serrer *participe rÃ©sultatif )
doÌ€rogoto,doÌ€rogotoâ†’ÌŒvi.
dorogoto,doÌ€rogotoâ†’ÌŒvi.
dÉ”ÌrÉ”gu,dÉ”ÌrÉ”guâ†’ÌŒâ†’ 40drÉ”Ìgu.
dÉ”rÉ”gu,dÉ”ÌrÉ”guâ†’ÌŒâ†’ 40drÉ”Ìgu.
dÃ²rÃ²gu,dÉ”ÌrÉ”guâ†’ÌŒâ†’ 40drÉ”Ìgu.
dÉ”ÌrÉ”gutala,dÉ”ÌrÉ”gutala( drogue prendre *agent permanent )drÉ”Ìgutala.
dÉ”rÉ”gutala,dÉ”ÌrÉ”gutala( drogue prendre *agent permanent )drÉ”Ìgutala.
dÃ²rÃ²gutala,dÉ”ÌrÉ”gutala( drogue prendre *agent permanent )drÉ”Ìgutala.
doÌrokili,doÌrokili( bourses oeuf )
dorokili,doÌrokili( bourses oeuf )
doÌroko,doÌrokoâ†’ÌŒâ†’ 9â†’n : 25vt.doÌrogo;doÌroga.
doroko,doÌrokoâ†’ÌŒâ†’ 9â†’n : 25vt.doÌrogo;doÌroga.
dÉ”ÌrÉ”mÉ›,dÉ”ÌrÉ”mÉ›â†’ÌŒâ†’ 451dÉ”ÌrÉ”ÌŒmÉ›Ì.Ar. dirham 'drahme'
dÉ”rÉ”mÉ›,dÉ”ÌrÉ”mÉ›â†’ÌŒâ†’ 451dÉ”ÌrÉ”ÌŒmÉ›Ì.Ar. dirham 'drahme'
dÃ²rÃ²mÃ¨,dÉ”ÌrÉ”mÉ›â†’ÌŒâ†’ 451dÉ”ÌrÉ”ÌŒmÉ›Ì.Ar. dirham 'drahme'
dÉ”ÌrÉ”n,dÉ”ÌrÉ”nâ†’ÌŒâ†’ 567
dÉ”rÉ”n,dÉ”ÌrÉ”nâ†’ÌŒâ†’ 567
dÃ²rÃ²n,dÉ”ÌrÉ”nâ†’ÌŒâ†’ 567
doroni,doroniâ†’ÌŒâ†’ 2
dororan,dororanâ†’ÌŒ
dose,Doseâ†’ÌŒ
dÉ”si,DÉ”siâ†’ÌŒ
dÃ²si,DÉ”siâ†’ÌŒ
doÌsiyÉ›n,doÌsiyÉ›nâ†’ÌŒdaÌsan;doÌsyan.
dosiyÉ›n,doÌsiyÉ›nâ†’ÌŒdaÌsan;doÌsyan.
dosiyÃ¨n,doÌsiyÉ›nâ†’ÌŒdaÌsan;doÌsyan.
doÌso,doÌsoâ†’ÌŒâ†’ 3
doso,doÌsoâ†’ÌŒâ†’ 3
doÌ€sokodosoko,doÌ€sokodosokoâ†’ÌŒ
dosokodosoko,doÌ€sokodosokoâ†’ÌŒ
doÌsokÉ”rÉ”,doÌsokÉ”rÉ”( gros.chien.mÃ¢le mÃ¢le.adulte )
dosokÉ”rÉ”,doÌsokÉ”rÉ”( gros.chien.mÃ¢le mÃ¢le.adulte )
dosokÃ²rÃ²,doÌsokÉ”rÉ”( gros.chien.mÃ¢le mÃ¢le.adulte )
dÉ”Ì€surun,dÉ”Ì€surun( station.debout court )jÉ”Ì€surun.dÉ”Ì€surun.
dÉ”surun,dÉ”Ì€surun( station.debout court )jÉ”Ì€surun.dÉ”Ì€surun.
dÃ²surun,dÉ”Ì€surun( station.debout court )jÉ”Ì€surun.dÉ”Ì€surun.
doÌsyan,doÌsyanâ†’ÌŒâ†’ 1doÌsiyÉ›n.daÌsan;doÌsyan.
dosyan,doÌsyanâ†’ÌŒâ†’ 1doÌsiyÉ›n.daÌsan;doÌsyan.
dÉ”ÌwÉ›rÉ›,dÉ”ÌwÉ›rÉ›( certain autre )
dÉ”wÉ›rÉ›,dÉ”ÌwÉ›rÉ›( certain autre )
dÃ²wÃ¨rÃ¨,dÉ”ÌwÉ›rÉ›( certain autre )
doÌyi,doÌyiâ†’ÌŒ
doyi,doÌyiâ†’ÌŒ
dÉ”Ìyi,dÉ”Ìyiâ†’ÌŒâ†’ 1
dÉ”yi,dÉ”Ìyiâ†’ÌŒâ†’ 1
dÃ²yi,dÉ”Ìyiâ†’ÌŒâ†’ 1
doyila,Doyilaâ†’ÌŒVoir entrÃ©e principale :DÉ”yila.
dÉ”yila,DÉ”yilaâ†’ÌŒDoyila.
dÃ²yila,DÉ”yilaâ†’ÌŒDoyila.
dÉ”Ìyili,dÉ”Ìyiliâ†’ÌŒjÉ”Ìyili.
dÉ”yili,dÉ”Ìyiliâ†’ÌŒjÉ”Ìyili.
dÃ²yili,dÉ”Ìyiliâ†’ÌŒjÉ”Ìyili.
draÌ€,draÌ€â†’ÌŒdaÌ€ra.draÌ€.Source :fr : mettre dans de beaux draps ?
dra,draÌ€â†’ÌŒdaÌ€ra.draÌ€.Source :fr : mettre dans de beaux draps ?
draba,Drabaâ†’ÌŒ
draÌli,draÌliâ†’ÌŒdaÌrali.draÌli.
drali,draÌliâ†’ÌŒdaÌrali.draÌli.
dramÉ›,DramÉ›â†’ÌŒVoir :DaramÉ›.(tanneurs.)
dramÃ¨,DramÉ›â†’ÌŒVoir :DaramÉ›.(tanneurs.)
dramera,Drameraâ†’ÌŒDaramera.(Bergers.)
draÌ€wela,DraÌ€welaâ†’ÌŒ
drawela,DraÌ€welaâ†’ÌŒ
drÉ›ÌÉ›,drÉ›ÌÉ›â†’ÌŒdÉ›ÌrrÉ›.dÉ›ÌrÉ›tÉ›tÉ›;dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
drÉ›É›,drÉ›ÌÉ›â†’ÌŒdÉ›ÌrrÉ›.dÉ›ÌrÉ›tÉ›tÉ›;dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
drÃ¨e,drÉ›ÌÉ›â†’ÌŒdÉ›ÌrrÉ›.dÉ›ÌrÉ›tÉ›tÉ›;dÉ›ÌrÉ›É›;drÉ›ÌÉ›.
drÉ”Ìgu,drÉ”Ìguâ†’ÌŒdÉ”ÌrÉ”gu.drÉ”Ìgu.
drÉ”gu,drÉ”Ìguâ†’ÌŒdÉ”ÌrÉ”gu.drÉ”Ìgu.
drÃ²gu,drÉ”Ìguâ†’ÌŒdÉ”ÌrÉ”gu.drÉ”Ìgu.
drÉ”Ìgutala,drÉ”Ìgutala( drogue prendre *agent permanent )dÉ”ÌrÉ”gutala.drÉ”Ìgutala.
drÉ”gutala,drÉ”Ìgutala( drogue prendre *agent permanent )dÉ”ÌrÉ”gutala.drÉ”Ìgutala.
drÃ²gutala,drÉ”Ìgutala( drogue prendre *agent permanent )dÉ”ÌrÉ”gutala.drÉ”Ìgutala.
duÌ,duÌâ†’ÌŒâ†’ 827
du,duÌâ†’ÌŒâ†’ 827
duÌ€,duÌ€â†’ÌŒâ†’ 8â†’n : 2Voir entrÃ©e principale :duÌ€n.
duÌba,duÌbaâ†’ÌŒduÌfa.
duba,duÌbaâ†’ÌŒduÌfa.
duÌ€ba,duÌ€baâ†’ÌŒâ†’ 6duÌ€ga.duÌ€wa;duÌ€fa;duÌ€baa.ar: du`a' = invocation
duÌ€baa,duÌ€baaâ†’ÌŒduÌ€ga.duÌ€wa;duÌ€ba;duÌ€fa;duÌ€baa.ar: du`a' = invocation
dubaa,duÌ€baaâ†’ÌŒduÌ€ga.duÌ€wa;duÌ€ba;duÌ€fa;duÌ€baa.ar: du`a' = invocation
duÌ€babu,duÌ€babuâ†’ÌŒvi.
dubabu,duÌ€babuâ†’ÌŒvi.
dubabugu,Dubabuguâ†’ÌŒDugabugu.
duÌ€babuma,duÌ€babuma( bÃ©nÃ©diction *comme de )
dubabuma,duÌ€babuma( bÃ©nÃ©diction *comme de )
duÌ€baden,duÌ€baden( bÃ©nÃ©diction enfant )Voir entrÃ©e principale :duÌ€gaden.
dubaden,duÌ€baden( bÃ©nÃ©diction enfant )Voir entrÃ©e principale :duÌ€gaden.
duÌbalen,duÌbalenâ†’ÌŒ
dubalen,duÌbalenâ†’ÌŒ
duÌbaÌ€len,duÌbaÌ€lenâ†’ÌŒâ†’ 11duÌgaÌ€len;duÌfaÌ€len;nduÌbaÌ€len;ntuÌfaÌ€len.
duÌ€balen,duÌ€balenâ†’ÌŒduÌ€ngare.duÌ€galen;duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
dubile,dubileâ†’ÌŒ
duÌdaÌ€du,duÌdaÌ€duâ†’ÌŒ
dudadu,duÌdaÌ€duâ†’ÌŒ
duÌden,duÌden( concession enfant )
duden,duÌden( concession enfant )
duÌ€duÌ€,DuÌ€duÌ€â†’ÌŒ
dudu,DuÌ€duÌ€â†’ÌŒ
duÌfa,"duÌfaâ†’ÌŒrn, fn.juÌfa.duÌfa;juÌga."
dufa,"duÌfaâ†’ÌŒrn, fn.juÌfa.duÌfa;juÌga."
duÌ€fa,duÌ€faâ†’ÌŒduÌ€ga.duÌ€fa.
duÌfakÉ›la,duÌfakÉ›la( divination faire *agent permanent )
dufakÉ›la,duÌfakÉ›la( divination faire *agent permanent )
dufakÃ¨la,duÌfakÉ›la( divination faire *agent permanent )
duÌfaÌ€len,duÌfaÌ€lenâ†’ÌŒâ†’ 4duÌbaÌ€len.duÌgaÌ€len;duÌfaÌ€len;nduÌbaÌ€len;ntuÌfaÌ€len.
dufalen,duÌfaÌ€lenâ†’ÌŒâ†’ 4duÌbaÌ€len.duÌgaÌ€len;duÌfaÌ€len;nduÌbaÌ€len;ntuÌfaÌ€len.
duÌ€famasa,duÌ€famasa( vautour roi )Voir entrÃ©e principale :duÌ€gamasa.
dufamasa,duÌ€famasa( vautour roi )Voir entrÃ©e principale :duÌ€gamasa.
duÌ€famaÌ€sakÉ”rÉ”,duÌ€famaÌ€sakÉ”rÉ”( vautour roi vieux )duÌ€gamaÌ€sakÉ”rÉ”.duÌ€famaÌ€sakÉ”rÉ”.
dufamasakÉ”rÉ”,duÌ€famaÌ€sakÉ”rÉ”( vautour roi vieux )duÌ€gamaÌ€sakÉ”rÉ”.duÌ€famaÌ€sakÉ”rÉ”.
dufamasakÃ²rÃ²,duÌ€famaÌ€sakÉ”rÉ”( vautour roi vieux )duÌ€gamaÌ€sakÉ”rÉ”.duÌ€famaÌ€sakÉ”rÉ”.
duÌfan,duÌfanâ†’ÌŒduÌga.duÌgan;duÌfa;duÌfan.
dufan,duÌfanâ†’ÌŒduÌga.duÌgan;duÌfa;duÌfan.
duÌ€fon,duÌ€fonâ†’ÌŒâ†’ 10
dufon,duÌ€fonâ†’ÌŒâ†’ 10
duÌga,duÌgaâ†’ÌŒâ†’ 1duÌgan;duÌfa;duÌfan.
duga,duÌgaâ†’ÌŒâ†’ 1duÌgan;duÌfa;duÌfan.
duÌ€ga,duÌ€gaâ†’ÌŒâ†’ 62duÌ€fa.
dugabugu,Dugabuguâ†’ÌŒVoir entrÃ©e principale :Dubabugu.
duÌ€gaden,duÌ€gaden( bÃ©nÃ©diction enfant )duÌ€baden.
dugaden,duÌ€gaden( bÃ©nÃ©diction enfant )duÌ€baden.
duÌgaÌ€len,duÌgaÌ€lenâ†’ÌŒâ†’ 1duÌbaÌ€len.duÌfaÌ€len;nduÌbaÌ€len;ntuÌfaÌ€len.
dugalen,duÌgaÌ€lenâ†’ÌŒâ†’ 1duÌbaÌ€len.duÌfaÌ€len;nduÌbaÌ€len;ntuÌfaÌ€len.
duÌ€galen,duÌ€galenâ†’ÌŒâ†’ 10duÌ€ngare.duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
duÌ€gamasa,duÌ€gamasa( vautour roi )duÌ€famasa.
dugamasa,duÌ€gamasa( vautour roi )duÌ€famasa.
duÌ€gamaÌ€sakÉ”rÉ”,duÌ€gamaÌ€sakÉ”rÉ”( vautour roi vieux )duÌ€famaÌ€sakÉ”rÉ”.
dugamasakÉ”rÉ”,duÌ€gamaÌ€sakÉ”rÉ”( vautour roi vieux )duÌ€famaÌ€sakÉ”rÉ”.
dugamasakÃ²rÃ²,duÌ€gamaÌ€sakÉ”rÉ”( vautour roi vieux )duÌ€famaÌ€sakÉ”rÉ”.
duÌgan,duÌganâ†’ÌŒâ†’ 3duÌga.duÌfa;duÌfan.
dugan,duÌganâ†’ÌŒâ†’ 3duÌga.duÌfa;duÌfan.
duÌ€gan,duÌ€ganâ†’ÌŒjuÌ€gan.
dugaÉ²É›,dugaÉ²É›â†’ÌŒVoir entrÃ©e principale :duwaÉ²É›.
duganyÃ¨,dugaÉ²É›â†’ÌŒVoir entrÃ©e principale :duwaÉ²É›.
dugansi,Dugansiâ†’ÌŒSisigo.Voir entrÃ©e principale :Dukansi.DuÌ€wansiÌ;Dukansi.(originaires de Wuluma (Nord de Kayes). Forgerons (tagu).)
duÌ€gare,duÌ€gareâ†’ÌŒduÌ€ngare.duÌ€galen;duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
dugare,duÌ€gareâ†’ÌŒduÌ€ngare.duÌ€galen;duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
duÌ€garen,duÌ€garenâ†’ÌŒduÌ€ngare.duÌ€galen;duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
dugaren,duÌ€garenâ†’ÌŒduÌ€ngare.duÌ€galen;duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
duÌ€gawu,duÌ€gawuâ†’ÌŒâ†’ 95duÌ€babu;duÌ€wawu.
dugawu,duÌ€gawuâ†’ÌŒâ†’ 95duÌ€babu;duÌ€wawu.
duÌgeduge,duÌgedugeâ†’ÌŒVoir entrÃ©e principale :duÌgudugu.
dugeduge,duÌgedugeâ†’ÌŒVoir entrÃ©e principale :duÌgudugu.
duÌ€gu,duÌ€guâ†’ÌŒâ†’ 1
dugu,duÌ€guâ†’ÌŒâ†’ 1
duÌ€guba,DuÌ€gubaâ†’ÌŒâ†’n.prop : 1
duguba,DuÌ€gubaâ†’ÌŒâ†’n.prop : 1
duÌ€guci,duÌ€guci( terre frapper )
duguci,duÌ€guci( terre frapper )
duÌ€gucila,duÌ€gucila( terre frapper *agent permanent )
dugucila,duÌ€gucila( terre frapper *agent permanent )
duÌ€gudÉ›gÉ›,duÌ€gudÉ›gÉ›â†’ÌŒvr.
dugudÉ›gÉ›,duÌ€gudÉ›gÉ›â†’ÌŒvr.
dugudÃ¨gÃ¨,duÌ€gudÉ›gÉ›â†’ÌŒvr.
duÌ€guden,duÌ€guden( terre enfant )
duguden,duÌ€guden( terre enfant )
duÌgudugu,duÌguduguâ†’ÌŒâ†’ 1duÌgeduge.
dugudugu,duÌguduguâ†’ÌŒâ†’ 1duÌgeduge.
duÌ€gudugu,duÌ€guduguâ†’ÌŒ
duÌ€guduÌ€gu,duÌ€guduÌ€guâ†’ÌŒ
duÌ€gufana,DuÌ€gufanaâ†’ÌŒ
dugufana,DuÌ€gufanaâ†’ÌŒ
duÌ€gujÉ›,duÌ€gujÉ›( terre blanc )
dugujÉ›,duÌ€gujÉ›( terre blanc )
dugujÃ¨,duÌ€gujÉ›( terre blanc )
duÌ€gujÉ›da,duÌ€gujÉ›da( aube [ terre blanc ] bouche )duÌ€gujÉ›nda.
dugujÉ›da,duÌ€gujÉ›da( aube [ terre blanc ] bouche )duÌ€gujÉ›nda.
dugujÃ¨da,duÌ€gujÉ›da( aube [ terre blanc ] bouche )duÌ€gujÉ›nda.
duÌ€gujÉ›nda,duÌ€gujÉ›nda( aube [ terre blanc ] bouche )duÌ€gujÉ›da.duÌ€gujÉ›nda.
dugujÉ›nda,duÌ€gujÉ›nda( aube [ terre blanc ] bouche )duÌ€gujÉ›da.duÌ€gujÉ›nda.
dugujÃ¨nda,duÌ€gujÉ›nda( aube [ terre blanc ] bouche )duÌ€gujÉ›da.duÌ€gujÉ›nda.
duÌ€gujukÉ”rÉ”sa,duÌ€gujukÉ”rÉ”sa( terre dessous [ derriÃ¨re sous ] serpent )
dugujukÉ”rÉ”sa,duÌ€gujukÉ”rÉ”sa( terre dessous [ derriÃ¨re sous ] serpent )
dugujukÃ²rÃ²sa,duÌ€gujukÉ”rÉ”sa( terre dessous [ derriÃ¨re sous ] serpent )
duÌ€gukolo,duÌ€gukolo( terre os )
dugukolo,duÌ€gukolo( terre os )
duÌ€gukolokunsi,duÌ€gukolokunsi( terre [ terre os ] cheveux [ tÃªte ] )
dugukolokunsi,duÌ€gukolokunsi( terre [ terre os ] cheveux [ tÃªte ] )
duÌ€gukolonÉ”,duÌ€gukolonÉ”( terre [ terre os ] lÃ©cher )Voir entrÃ©e principale :duÌ€gukolonÉ”n.
dugukolonÉ”,duÌ€gukolonÉ”( terre [ terre os ] lÃ©cher )Voir entrÃ©e principale :duÌ€gukolonÉ”n.
dugukolonÃ²,duÌ€gukolonÉ”( terre [ terre os ] lÃ©cher )Voir entrÃ©e principale :duÌ€gukolonÉ”n.
duÌ€gukolonÉ”n,duÌ€gukolonÉ”n( terre [ terre os ] lÃ©cher )duÌ€gukolonÉ”.
dugukolonÉ”n,duÌ€gukolonÉ”n( terre [ terre os ] lÃ©cher )duÌ€gukolonÉ”.
dugukolonÃ²n,duÌ€gukolonÉ”n( terre [ terre os ] lÃ©cher )duÌ€gukolonÉ”.
duÌ€gukolosaÌ€nin,duÌ€gukolosaÌ€nin( terre [ terre os ] serpent *diminutif )
dugukolosanin,duÌ€gukolosaÌ€nin( terre [ terre os ] serpent *diminutif )
duÌ€gukoloyÉ›rÉ›yÉ›rÉ›,duÌ€gukoloyÉ›rÉ›yÉ›rÉ›( terre [ terre os ] trembler )
dugukoloyÉ›rÉ›yÉ›rÉ›,duÌ€gukoloyÉ›rÉ›yÉ›rÉ›( terre [ terre os ] trembler )
dugukoloyÃ¨rÃ¨yÃ¨rÃ¨,duÌ€gukoloyÉ›rÉ›yÉ›rÉ›( terre [ terre os ] trembler )
duÌ€gukÉ”nÉ”na,duÌ€gukÉ”nÉ”na( terre dans *nom de lieu )
dugukÉ”nÉ”na,duÌ€gukÉ”nÉ”na( terre dans *nom de lieu )
dugukÃ²nÃ²na,duÌ€gukÉ”nÉ”na( terre dans *nom de lieu )
duÌ€gukuna,DuÌ€gukunaâ†’ÌŒDuÌ€gukunan.
dugukuna,DuÌ€gukunaâ†’ÌŒDuÌ€gukunan.
duÌ€gukunan,DuÌ€gukunanâ†’ÌŒVoir entrÃ©e principale :DuÌ€gukuna.
dugukunan,DuÌ€gukunanâ†’ÌŒVoir entrÃ©e principale :DuÌ€gukuna.
duÌ€gukunsigi,duÌ€gukunsigi( terre cheveux [ tÃªte ] )
dugukunsigi,duÌ€gukunsigi( terre cheveux [ tÃªte ] )
duÌ€gulen,duÌ€gulenâ†’ÌŒâ†’ 65
dugulen,duÌ€gulenâ†’ÌŒâ†’ 65
duÌ€gulentÉ”gÉ”,duÌ€gulentÉ”gÉ”( autochtone nom )
dugulentÉ”gÉ”,duÌ€gulentÉ”gÉ”( autochtone nom )
dugulentÃ²gÃ²,duÌ€gulentÉ”gÉ”( autochtone nom )
duÌ€gulenya,duÌ€gulenya( autochtone *abstractif )
dugulenya,duÌ€gulenya( autochtone *abstractif )
duÌ€gumada,duÌ€gumada( terre *Ã  bouche )
dugumada,duÌ€gumada( terre *Ã  bouche )
duÌ€gumadagannin,duÌ€gumadagannin( terre *Ã  arbre.Afzelia.africana *diminutif )duÌ€gumadanganin.
dugumadagannin,duÌ€gumadagannin( terre *Ã  arbre.Afzelia.africana *diminutif )duÌ€gumadanganin.
duÌ€gumadanganin,duÌ€gumadanganin( terre *Ã  arbre.Afzelia.africana *diminutif )Voir entrÃ©e principale :duÌ€gumadagannin.
dugumadanganin,duÌ€gumadanganin( terre *Ã  arbre.Afzelia.africana *diminutif )Voir entrÃ©e principale :duÌ€gumadagannin.
duÌ€gumadawolo,duÌ€gumadawolo( terre *Ã  lÃ¨vre [ bouche peau ] )
dugumadawolo,duÌ€gumadawolo( terre *Ã  lÃ¨vre [ bouche peau ] )
duÌ€gumafÉ›n,duÌ€gumafÉ›n( terre *Ã  chose )
dugumafÉ›n,duÌ€gumafÉ›n( terre *Ã  chose )
dugumafÃ¨n,duÌ€gumafÉ›n( terre *Ã  chose )
duÌ€gumakalan,duÌ€gumakalan( terre *Ã  lecture )
dugumakalan,duÌ€gumakalan( terre *Ã  lecture )
duÌ€gumakÉ›lÉ›cÉ›,duÌ€gumakÉ›lÉ›cÉ›( terre *Ã  soldat [ querelle mÃ¢le ] )
dugumakÉ›lÉ›cÉ›,duÌ€gumakÉ›lÉ›cÉ›( terre *Ã  soldat [ querelle mÃ¢le ] )
dugumakÃ¨lÃ¨cÃ¨,duÌ€gumakÉ›lÉ›cÉ›( terre *Ã  soldat [ querelle mÃ¢le ] )
duÌ€gumala,duÌ€gumala( terre *comme de *nom de lieu )Voir entrÃ©e principale :duÌ€gumana.
dugumala,duÌ€gumala( terre *comme de *nom de lieu )Voir entrÃ©e principale :duÌ€gumana.
duÌ€gumana,duÌ€gumana( terre *comme de *nom de lieu )duÌ€gumala.
dugumana,duÌ€gumana( terre *comme de *nom de lieu )duÌ€gumala.
duÌ€gumaÉ²amaku,duÌ€gumaÉ²amaku( terre *Ã  gingembre )
dugumaÉ²amaku,duÌ€gumaÉ²amaku( terre *Ã  gingembre )
dugumanyamaku,duÌ€gumaÉ²amaku( terre *Ã  gingembre )
duÌ€gumanaso,duÌ€gumanaso( terre *comme de *nom de lieu maison )
dugumanaso,duÌ€gumanaso( terre *comme de *nom de lieu maison )
duÌ€gumasa,duÌ€gumasa( terre roi )
dugumasa,duÌ€gumasa( terre roi )
duÌ€gumasara,duÌ€gumasara( terre *Ã  paie )
dugumasara,duÌ€gumasara( terre *Ã  paie )
duÌ€gumata,duÌ€gumata( terre *Ã  propriÃ©tÃ© )
dugumata,duÌ€gumata( terre *Ã  propriÃ©tÃ© )
duÌ€gumÉ›nÉ›,duÌ€gumÉ›nÉ›( terre fourmi.sp )
dugumÉ›nÉ›,duÌ€gumÉ›nÉ›( terre fourmi.sp )
dugumÃ¨nÃ¨,duÌ€gumÉ›nÉ›( terre fourmi.sp )
duÌgun,duÌgunâ†’ÌŒbuÌgun.duÌgun.
dugun,duÌgunâ†’ÌŒbuÌgun.duÌgun.
duÌ€gura,duÌ€guraâ†’ÌŒâ†’ 3doÌ€gora.
dugura,duÌ€guraâ†’ÌŒâ†’ 3doÌ€gora.
duÌgure,duÌgureâ†’ÌŒ
dugure,duÌgureâ†’ÌŒ
duÌ€gure,duÌ€gureâ†’ÌŒ
duÌ€gurÉ”sa,duÌ€gurÉ”sa( terre dans serpent )duÌ€gurÉ”sanin.
dugurÉ”sa,duÌ€gurÉ”sa( terre dans serpent )duÌ€gurÉ”sanin.
dugurÃ²sa,duÌ€gurÉ”sa( terre dans serpent )duÌ€gurÉ”sanin.
duÌ€gurÉ”sanin,duÌ€gurÉ”sanin( terre dans serpent *diminutif )Voir entrÃ©e principale :duÌ€gurÉ”sa.
dugurÉ”sanin,duÌ€gurÉ”sanin( terre dans serpent *diminutif )Voir entrÃ©e principale :duÌ€gurÉ”sa.
dugurÃ²sanin,duÌ€gurÉ”sanin( terre dans serpent *diminutif )Voir entrÃ©e principale :duÌ€gurÉ”sa.
duÌguru,duÌguruâ†’ÌŒduÌguu.
duguru,duÌguruâ†’ÌŒduÌguu.
duÌ€gurudÉ›gÉ›rÉ›,duÌ€gurudÉ›gÉ›rÉ›â†’ÌŒvi/vr.
dugurudÉ›gÉ›rÉ›,duÌ€gurudÉ›gÉ›rÉ›â†’ÌŒvi/vr.
dugurudÃ¨gÃ¨rÃ¨,duÌ€gurudÉ›gÉ›rÉ›â†’ÌŒvi/vr.
duÌ€gusa,duÌ€gusa( terre serpent )
dugusa,duÌ€gusa( terre serpent )
duÌ€gusajÉ›,duÌ€gusajÉ›( terre blanc )duÌ€gusÉ›jÉ›.duÌ€gusajÉ›.
dugusajÉ›,duÌ€gusajÉ›( terre blanc )duÌ€gusÉ›jÉ›.duÌ€gusajÉ›.
dugusajÃ¨,duÌ€gusajÉ›( terre blanc )duÌ€gusÉ›jÉ›.duÌ€gusajÉ›.
duÌ€gusÉ›,duÌ€gusÉ›( terre )duÌ€gusa.
dugusÉ›,duÌ€gusÉ›( terre )duÌ€gusa.
dugusÃ¨,duÌ€gusÉ›( terre )duÌ€gusa.
duÌ€gusÉ›gÉ›,duÌ€gusÉ›gÉ›( terre salpÃªtre )
dugusÉ›gÉ›,duÌ€gusÉ›gÉ›( terre salpÃªtre )
dugusÃ¨gÃ¨,duÌ€gusÉ›gÉ›( terre salpÃªtre )
duÌ€gusÉ›jÉ›,duÌ€gusÉ›jÉ›( terre blanc )duÌ€gusajÉ›.
dugusÉ›jÉ›,duÌ€gusÉ›jÉ›( terre blanc )duÌ€gusajÉ›.
dugusÃ¨jÃ¨,duÌ€gusÉ›jÉ›( terre blanc )duÌ€gusajÉ›.
duÌ€gusen,duÌ€gusen( terre jambe )
dugusen,duÌ€gusen( terre jambe )
duÌ€gutaa,duÌ€gutaa( terre aller )duÌ€gutaga.
dugutaa,duÌ€gutaa( terre aller )duÌ€gutaga.
duÌ€gutaga,duÌ€gutaga( terre aller )Voir entrÃ©e principale :duÌ€gutaa.
dugutaga,duÌ€gutaga( terre aller )Voir entrÃ©e principale :duÌ€gutaa.
duÌ€gutÉ›Ì€nÉ›,duÌ€gutÉ›Ì€nÉ›( terre tabou )
dugutÉ›nÉ›,duÌ€gutÉ›Ì€nÉ›( terre tabou )
dugutÃ¨nÃ¨,duÌ€gutÉ›Ì€nÉ›( terre tabou )
duÌ€gutigi,duÌ€gutigi( terre maÃ®tre )
dugutigi,duÌ€gutigi( terre maÃ®tre )
duÌ€gutigibugu,DuÌ€gutigibuguâ†’ÌŒ
dugutigibugu,DuÌ€gutigibuguâ†’ÌŒ
duÌ€gutigiya,duÌ€gutigiya( chef.de.village [ terre maÃ®tre ] *abstractif )
dugutigiya,duÌ€gutigiya( chef.de.village [ terre maÃ®tre ] *abstractif )
duÌ€gutigi-y'-aÌn-weÌle,duÌ€gutigi-y'-aÌn-weÌle( chef.de.village [ terre maÃ®tre ] *perfectif transitif *nous appeler )
dugutigi-y'-an-wele,duÌ€gutigi-y'-aÌn-weÌle( chef.de.village [ terre maÃ®tre ] *perfectif transitif *nous appeler )
duÌ€gutila,duÌ€gutila( terre moitiÃ© )duÌ€gutilama.
dugutila,duÌ€gutila( terre moitiÃ© )duÌ€gutilama.
duÌ€gutilama,duÌ€gutilama( terre moitiÃ© *comme de )Voir entrÃ©e principale :duÌ€gutila.
dugutilama,duÌ€gutilama( terre moitiÃ© *comme de )Voir entrÃ©e principale :duÌ€gutila.
duÌ€guturu,duÌ€guturu( terre planter )
duguturu,duÌ€guturu( terre planter )
duÌguu,duÌguuâ†’ÌŒVoir entrÃ©e principale :duÌguru.
duguu,duÌguuâ†’ÌŒVoir entrÃ©e principale :duÌguru.
dukansi,Dukansiâ†’ÌŒSisigo.DuÌ€wansiÌ;Dugansi.(originaires de Wuluma (Nord de Kayes). Forgerons (tagu).)
dukare,Dukareâ†’ÌŒ
duÌkÉ›nÉ›,duÌkÉ›nÉ›( concession clartÃ© )
dukÉ›nÉ›,duÌkÉ›nÉ›( concession clartÃ© )
dukÃ¨nÃ¨,duÌkÉ›nÉ›( concession clartÃ© )
duÌkÉ”nÉ”mÉ”gÉ”,duÌkÉ”nÉ”mÉ”gÉ”( concession dans homme )
dukÉ”nÉ”mÉ”gÉ”,duÌkÉ”nÉ”mÉ”gÉ”( concession dans homme )
dukÃ²nÃ²mÃ²gÃ²,duÌkÉ”nÉ”mÉ”gÉ”( concession dans homme )
duÌkuÌ€re,DuÌkuÌ€reâ†’ÌŒTÉ”ntigi. Ð—ÐµÐ¼Ð»ÐµÐ´ÐµÐ»ÑŒÑ†Ñ‹.
dukure,DuÌkuÌ€reâ†’ÌŒTÉ”ntigi. Ð—ÐµÐ¼Ð»ÐµÐ´ÐµÐ»ÑŒÑ†Ñ‹.
dulayi,Dulayiâ†’ÌŒAbdulayi.Abdulaye;Abudulayi;Abudulaye;AbudÉ›li;Abuduli;Abudulu;Abdlaye;Abdul;AÌ€buduÌ€;Abilayi;Duleyi;AÌbuÌ€lo.
duÌlen,duÌlenâ†’ÌŒâ†’ 5
dulen,duÌlenâ†’ÌŒâ†’ 5
duÌ€lenya,duÌ€lenya( courber *participe rÃ©sultatif *abstractif )duÌ€nnenya.duÌ€lenya.
dulenya,duÌ€lenya( courber *participe rÃ©sultatif *abstractif )duÌ€nnenya.duÌ€lenya.
duleyi,Duleyiâ†’ÌŒAbdulayi.Abdulaye;Abudulayi;Abudulaye;AbudÉ›li;Abuduli;Abudulu;Abdlaye;Abdul;AÌ€buduÌ€;Abilayi;Dulayi;AÌbuÌ€lo.
duÌ€li,duÌ€liâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duli,duÌ€liâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duÌ€lÉ”,duÌ€lÉ”â†’ÌŒdÉ”Ì€lÉ”.dlÉ”Ì€.
dulÉ”,duÌ€lÉ”â†’ÌŒdÉ”Ì€lÉ”.dlÉ”Ì€.
dulÃ²,duÌ€lÉ”â†’ÌŒdÉ”Ì€lÉ”.dlÉ”Ì€.
duÌ€lÉ”bo,duÌ€lÉ”bo( biÃ¨re.de.mil excrÃ©ment )dÉ”Ì€lÉ”bo.duÌ€lÉ”bo;dlÉ”Ì€bo.
dulÉ”bo,duÌ€lÉ”bo( biÃ¨re.de.mil excrÃ©ment )dÉ”Ì€lÉ”bo.duÌ€lÉ”bo;dlÉ”Ì€bo.
dulÃ²bo,duÌ€lÉ”bo( biÃ¨re.de.mil excrÃ©ment )dÉ”Ì€lÉ”bo.duÌ€lÉ”bo;dlÉ”Ì€bo.
duÌ€lÉ”donna,duÌ€lÉ”donna( biÃ¨re.de.mil entrer *agent permanent )dÉ”Ì€lÉ”donna.duÌ€lÉ”donna;dlÉ”Ì€donna.
dulÉ”donna,duÌ€lÉ”donna( biÃ¨re.de.mil entrer *agent permanent )dÉ”Ì€lÉ”donna.duÌ€lÉ”donna;dlÉ”Ì€donna.
dulÃ²donna,duÌ€lÉ”donna( biÃ¨re.de.mil entrer *agent permanent )dÉ”Ì€lÉ”donna.duÌ€lÉ”donna;dlÉ”Ì€donna.
duÌ€lÉ”gÉ›rÉ›n,duÌ€lÉ”gÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dulÉ”gÉ›rÉ›n,duÌ€lÉ”gÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dulÃ²gÃ¨rÃ¨n,duÌ€lÉ”gÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
duÌ€lÉ”gwÉ›rÉ›n,duÌ€lÉ”gwÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dulÉ”gwÉ›rÉ›n,duÌ€lÉ”gwÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
dulÃ²gwÃ¨rÃ¨n,duÌ€lÉ”gwÉ›rÉ›n( biÃ¨re.de.mil Ã©vaporer )dÉ”Ì€lÉ”gÉ›rÉ›n.duÌ€lÉ”gÉ›rÉ›n;dlÉ”Ì€gÉ›rÉ›n;dÉ”Ì€lÉ”gwÉ›rÉ›n;duÌ€lÉ”gwÉ›rÉ›n;dlÉ”Ì€gwÉ›rÉ›n.
duÌ€lÉ”juru,duÌ€lÉ”juru( biÃ¨re.de.mil corde )dÉ”Ì€lÉ”juru.duÌ€lÉ”juru;dlÉ”Ì€juru.
dulÉ”juru,duÌ€lÉ”juru( biÃ¨re.de.mil corde )dÉ”Ì€lÉ”juru.duÌ€lÉ”juru;dlÉ”Ì€juru.
dulÃ²juru,duÌ€lÉ”juru( biÃ¨re.de.mil corde )dÉ”Ì€lÉ”juru.duÌ€lÉ”juru;dlÉ”Ì€juru.
duÌ€lÉ”kasila,duÌ€lÉ”kasila( biÃ¨re.de.mil pleurer *agent permanent )dÉ”Ì€lÉ”kasila.duÌ€lÉ”kasila;dlÉ”Ì€kasila.
dulÉ”kasila,duÌ€lÉ”kasila( biÃ¨re.de.mil pleurer *agent permanent )dÉ”Ì€lÉ”kasila.duÌ€lÉ”kasila;dlÉ”Ì€kasila.
dulÃ²kasila,duÌ€lÉ”kasila( biÃ¨re.de.mil pleurer *agent permanent )dÉ”Ì€lÉ”kasila.duÌ€lÉ”kasila;dlÉ”Ì€kasila.
duÌ€loki,duÌ€lokiâ†’ÌŒâ†’ 29duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
duloki,duÌ€lokiâ†’ÌŒâ†’ 29duÌ€lÉ”ki;dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
duÌ€lÉ”ki,duÌ€lÉ”kiâ†’ÌŒâ†’ 75duÌ€loki.dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
dulÉ”ki,duÌ€lÉ”kiâ†’ÌŒâ†’ 75duÌ€loki.dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
dulÃ²ki,duÌ€lÉ”kiâ†’ÌŒâ†’ 75duÌ€loki.dÉ”Ì€lÉ”ki;dlÉ”Ì€ki;dloÌ€ki.
duÌ€lokoto,duÌ€lokotoâ†’ÌŒdloÌ€koto.
dulokoto,duÌ€lokotoâ†’ÌŒdloÌ€koto.
duÌ€Ì€lÉ”min,duÌ€Ì€lÉ”min( biÃ¨re.de.mil boire )dÉ”Ì€lÉ”min.duÌ€Ì€lÉ”min;dlÉ”Ì€min.
dulÉ”min,duÌ€Ì€lÉ”min( biÃ¨re.de.mil boire )dÉ”Ì€lÉ”min.duÌ€Ì€lÉ”min;dlÉ”Ì€min.
dulÃ²min,duÌ€Ì€lÉ”min( biÃ¨re.de.mil boire )dÉ”Ì€lÉ”min.duÌ€Ì€lÉ”min;dlÉ”Ì€min.
duÌ€lÉ”minna,duÌ€lÉ”minna( biÃ¨re.de.mil boire *agent permanent )dÉ”Ì€lÉ”minna.duÌ€lÉ”minna;dlÉ”Ì€minna.
dulÉ”minna,duÌ€lÉ”minna( biÃ¨re.de.mil boire *agent permanent )dÉ”Ì€lÉ”minna.duÌ€lÉ”minna;dlÉ”Ì€minna.
dulÃ²minna,duÌ€lÉ”minna( biÃ¨re.de.mil boire *agent permanent )dÉ”Ì€lÉ”minna.duÌ€lÉ”minna;dlÉ”Ì€minna.
duÌ€lÉ”mÉ”É”ni,duÌ€lÉ”mÉ”É”ni( biÃ¨re.de.mil ramollir )dÉ”Ì€lÉ”mÉ”É”ni.duÌ€lÉ”mÉ”É”ni;dlÉ”Ì€mÉ”É”ni.
dulÉ”mÉ”É”ni,duÌ€lÉ”mÉ”É”ni( biÃ¨re.de.mil ramollir )dÉ”Ì€lÉ”mÉ”É”ni.duÌ€lÉ”mÉ”É”ni;dlÉ”Ì€mÉ”É”ni.
dulÃ²mÃ²oni,duÌ€lÉ”mÉ”É”ni( biÃ¨re.de.mil ramollir )dÉ”Ì€lÉ”mÉ”É”ni.duÌ€lÉ”mÉ”É”ni;dlÉ”Ì€mÉ”É”ni.
duÌlon,duÌlonâ†’ÌŒâ†’ 51â†’n : 7â†’v-v : 1dloÌn;buÌlon;guÌlon.
dulon,duÌlonâ†’ÌŒâ†’ 51â†’n : 7â†’v-v : 1dloÌn;buÌlon;guÌlon.
duÌlondulonmugu,duÌlondulonmugu( poudre )
dulondulonmugu,duÌlondulonmugu( poudre )
duÌ€lÉ”tÉ”,duÌ€lÉ”tÉ”( biÃ¨re.de.mil *statif )dÉ”Ì€lÉ”tÉ”.duÌ€lÉ”tÉ”;dlÉ”Ì€tÉ”.
dulÉ”tÉ”,duÌ€lÉ”tÉ”( biÃ¨re.de.mil *statif )dÉ”Ì€lÉ”tÉ”.duÌ€lÉ”tÉ”;dlÉ”Ì€tÉ”.
dulÃ²tÃ²,duÌ€lÉ”tÉ”( biÃ¨re.de.mil *statif )dÉ”Ì€lÉ”tÉ”.duÌ€lÉ”tÉ”;dlÉ”Ì€tÉ”.
duÌ€lÉ”tÉ”ya,duÌ€lÉ”tÉ”ya( ivre [ biÃ¨re.de.mil *statif ] *abstractif )dÉ”Ì€lÉ”tÉ”ya.duÌ€lÉ”tÉ”ya;dlÉ”Ì€tÉ”ya.
dulÉ”tÉ”ya,duÌ€lÉ”tÉ”ya( ivre [ biÃ¨re.de.mil *statif ] *abstractif )dÉ”Ì€lÉ”tÉ”ya.duÌ€lÉ”tÉ”ya;dlÉ”Ì€tÉ”ya.
dulÃ²tÃ²ya,duÌ€lÉ”tÉ”ya( ivre [ biÃ¨re.de.mil *statif ] *abstractif )dÉ”Ì€lÉ”tÉ”ya.duÌ€lÉ”tÉ”ya;dlÉ”Ì€tÉ”ya.
duÌman,duÌman( agrÃ©able *adjectivateur )
duman,duÌman( agrÃ©able *adjectivateur )
duÌ€maÅ‹eÌ€re,duÌ€maÅ‹eÌ€reâ†’ÌŒVoir entrÃ©e principale :tuÌ€mawuÌ€le.
dumaÅ‹ere,duÌ€maÅ‹eÌ€reâ†’ÌŒVoir entrÃ©e principale :tuÌ€mawuÌ€le.
duÌ€maÌÅ‹eÌ€reÌ,duÌ€maÌÅ‹eÌ€reÌâ†’ÌŒtuÌ€mawule.
dumanzana,Dumanzanaâ†’ÌŒ
dumasi,Dumasiâ†’ÌŒ
duÌmÉ”gÉ”,duÌmÉ”gÉ”( concession homme )
dumÉ”gÉ”,duÌmÉ”gÉ”( concession homme )
dumÃ²gÃ²,duÌmÉ”gÉ”( concession homme )
duÌmu,duÌmuâ†’ÌŒâ†’ 2â†’n : 210vt.duÌn.duÌmu;duÌmun.
dumu,duÌmuâ†’ÌŒâ†’ 2â†’n : 210vt.duÌn.duÌmu;duÌmun.
duÌ€mu,duÌ€muâ†’ÌŒâ†’ 3duÌ€nu.
duÌmun,duÌmunâ†’ÌŒâ†’ 2â†’n : 214vt.duÌn.duÌmu;duÌmun.
dumun,duÌmunâ†’ÌŒâ†’ 2â†’n : 214vt.duÌn.duÌmu;duÌmun.
duÌmuni,duÌmuni( manger *nom d'action )
dumuni,duÌmuni( manger *nom d'action )
duÌmunibali,duÌmunibali( nourrir PTCP.NEG )
dumunibali,duÌmunibali( nourrir PTCP.NEG )
duÌmunibaliya,duÌmunibaliya( qui.ne.mange.pas [ nourrir PTCP.NEG ] *abstractif )
dumunibaliya,duÌmunibaliya( qui.ne.mange.pas [ nourrir PTCP.NEG ] *abstractif )
duÌmunibÉ”minÉ›n,duÌmunibÉ”minÉ›n( action.de.manger [ manger *nom d'action ] sortir outils )
dumunibÉ”minÉ›n,duÌmunibÉ”minÉ›n( action.de.manger [ manger *nom d'action ] sortir outils )
dumunibÃ²minÃ¨n,duÌmunibÉ”minÉ›n( action.de.manger [ manger *nom d'action ] sortir outils )
duÌmuniden,duÌmuniden( action.de.manger [ manger *nom d'action ] enfant )
dumuniden,duÌmuniden( action.de.manger [ manger *nom d'action ] enfant )
duÌmunidÉ”gÉ”,duÌmunidÉ”gÉ”( action.de.manger [ manger *nom d'action ] dÃ©sir )
dumunidÉ”gÉ”,duÌmunidÉ”gÉ”( action.de.manger [ manger *nom d'action ] dÃ©sir )
dumunidÃ²gÃ²,duÌmunidÉ”gÉ”( action.de.manger [ manger *nom d'action ] dÃ©sir )
duÌmunifÉ›n,duÌmunifÉ›n( action.de.manger [ manger *nom d'action ] chose )
dumunifÉ›n,duÌmunifÉ›n( action.de.manger [ manger *nom d'action ] chose )
dumunifÃ¨n,duÌmunifÉ›n( action.de.manger [ manger *nom d'action ] chose )
duÌmunikÉ›baliya,duÌmunikÉ›baliya( action.de.manger [ manger *nom d'action ] faire PTCP.NEG *abstractif )
dumunikÉ›baliya,duÌmunikÉ›baliya( action.de.manger [ manger *nom d'action ] faire PTCP.NEG *abstractif )
dumunikÃ¨baliya,duÌmunikÉ›baliya( action.de.manger [ manger *nom d'action ] faire PTCP.NEG *abstractif )
duÌmunikÉ›la,duÌmunikÉ›la( action.de.manger [ manger *nom d'action ] faire *agent permanent )
dumunikÉ›la,duÌmunikÉ›la( action.de.manger [ manger *nom d'action ] faire *agent permanent )
dumunikÃ¨la,duÌmunikÉ›la( action.de.manger [ manger *nom d'action ] faire *agent permanent )
duÌmunikÉ›minÉ›n,duÌmunikÉ›minÉ›n( action.de.manger [ manger *nom d'action ] faire outils )
dumunikÉ›minÉ›n,duÌmunikÉ›minÉ›n( action.de.manger [ manger *nom d'action ] faire outils )
dumunikÃ¨minÃ¨n,duÌmunikÉ›minÉ›n( action.de.manger [ manger *nom d'action ] faire outils )
duÌmunikÉ›É²É”gÉ”n,duÌmunikÉ›É²É”gÉ”n( action.de.manger [ manger *nom d'action ] faire *partenaire rÃ©ciproque )
dumunikÉ›É²É”gÉ”n,duÌmunikÉ›É²É”gÉ”n( action.de.manger [ manger *nom d'action ] faire *partenaire rÃ©ciproque )
dumunikÃ¨nyÃ²gÃ²n,duÌmunikÉ›É²É”gÉ”n( action.de.manger [ manger *nom d'action ] faire *partenaire rÃ©ciproque )
duÌmunimÉ”gÉ”,duÌmunimÉ”gÉ”( action.de.manger [ manger *nom d'action ] homme )
dumunimÉ”gÉ”,duÌmunimÉ”gÉ”( action.de.manger [ manger *nom d'action ] homme )
dumunimÃ²gÃ²,duÌmunimÉ”gÉ”( action.de.manger [ manger *nom d'action ] homme )
duÌmuniÅ‹ana,duÌmuniÅ‹ana( action.de.manger [ manger *nom d'action ] champion )
dumuniÅ‹ana,duÌmuniÅ‹ana( action.de.manger [ manger *nom d'action ] champion )
duÌmunintanya,duÌmunintanya( action.de.manger [ manger *nom d'action ] *privatif *abstractif )
dumunintanya,duÌmunintanya( action.de.manger [ manger *nom d'action ] *privatif *abstractif )
duÌmuniyÉ›lÉ›ma,duÌmuniyÉ›lÉ›ma( action.de.manger [ manger *nom d'action ] changer )
dumuniyÉ›lÉ›ma,duÌmuniyÉ›lÉ›ma( action.de.manger [ manger *nom d'action ] changer )
dumuniyÃ¨lÃ¨ma,duÌmuniyÉ›lÉ›ma( action.de.manger [ manger *nom d'action ] changer )
dumuya,Dumuyaâ†’ÌŒDunbiya.Dunbuya;Dunmuya.
duÌn,duÌnâ†’ÌŒâ†’ 1080â†’n : 227vt.duÌmu;duÌmun.
dun,duÌnâ†’ÌŒâ†’ 1080â†’n : 227vt.duÌmu;duÌmun.
duÌ€n,duÌ€nâ†’ÌŒâ†’ 36
duÌÉ²a,duÌÉ²aâ†’ÌŒdiÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
duÉ²a,duÌÉ²aâ†’ÌŒdiÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
dunya,duÌÉ²aâ†’ÌŒdiÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
duÌnan,duÌnanâ†’ÌŒâ†’ 212dnaÌn.
dunan,duÌnanâ†’ÌŒâ†’ 212dnaÌn.
duÌnanfana,DuÌnanfana( Ã©tranger repas )
dunanfana,DuÌnanfana( Ã©tranger repas )
duÌnanjigin,duÌnanjigin( Ã©tranger descendre )vt.dnaÌnjigin.
dunanjigin,duÌnanjigin( Ã©tranger descendre )vt.dnaÌnjigin.
duÌnanjiginso,duÌnanjiginso( accueillir [ Ã©tranger descendre ] maison )dnaÌnjiginso.
dunanjiginso,duÌnanjiginso( accueillir [ Ã©tranger descendre ] maison )dnaÌnjiginso.
duÌnankÉ›,duÌnankÉ›( Ã©tranger mÃ¢le )dnaÌnkÉ›.
dunankÉ›,duÌnankÉ›( Ã©tranger mÃ¢le )dnaÌnkÉ›.
dunankÃ¨,duÌnankÉ›( Ã©tranger mÃ¢le )dnaÌnkÉ›.
duÌnanmuso,duÌnanmuso( Ã©tranger femme )dnaÌnmuso.
dunanmuso,duÌnanmuso( Ã©tranger femme )dnaÌnmuso.
duÌnannama,duÌnannama( Ã©tranger *en tant que )dnaÌnnama.
dunannama,duÌnannama( Ã©tranger *en tant que )dnaÌnnama.
duÌnanya,duÌnanya( Ã©tranger *abstractif )dnaÌnya.
dunanya,duÌnanya( Ã©tranger *abstractif )dnaÌnya.
duna-pÉ›n,Duna-PÉ›nâ†’ÌŒ
duna-pÃ¨n,Duna-PÉ›nâ†’ÌŒ
duÌnbali,duÌnbali( manger PTCP.NEG )
dunbali,duÌnbali( manger PTCP.NEG )
dunbiya,Dunbiyaâ†’ÌŒDunbuya;Dumuya;Dunmuya.
dunbuya,Dunbuyaâ†’ÌŒDunbiya.Dumuya;Dunmuya.
duÌndala,duÌndala( manger bouche Ã  )
dundala,duÌndala( manger bouche Ã  )
duÌ€ndare,duÌ€ndareâ†’ÌŒâ†’ 1Source :FulfuldeÌ dunndare 'despotique'.
dundare,duÌ€ndareâ†’ÌŒâ†’ 1Source :FulfuldeÌ dunndare 'despotique'.
duÌnden,duÌndenâ†’ÌŒâ†’ 9
dunden,duÌndenâ†’ÌŒâ†’ 9
duÌ€nduguma,duÌ€nduguma( terre *Ã  )
dunduguma,duÌ€nduguma( terre *Ã  )
duÌnfÉ›n,duÌnfÉ›n( manger chose )
dunfÉ›n,duÌnfÉ›n( manger chose )
dunfÃ¨n,duÌnfÉ›n( manger chose )
dunfin,Dunfinâ†’ÌŒ
duÌ€nfin,duÌ€nfin( profond noir )
dunfin,duÌ€nfin( profond noir )
duÌ€nforoko,duÌ€nforoko( gÃ¢te-bois sac.en.peau )
dunforoko,duÌ€nforoko( gÃ¢te-bois sac.en.peau )
duÌ€ngare,duÌ€ngareâ†’ÌŒâ†’ 3duÌ€galen;duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
dungare,duÌ€ngareâ†’ÌŒâ†’ 3duÌ€galen;duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
duÌ€ngaren,duÌ€ngarenâ†’ÌŒduÌ€ngare.duÌ€galen;duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
dungaren,duÌ€ngarenâ†’ÌŒduÌ€ngare.duÌ€galen;duÌ€gare;duÌ€garen;duÌ€balen;duÌ€ngaren.
duÌ€nge,duÌ€ngeâ†’ÌŒâ†’ 43Source :SoninkÃ© duÌnkeÌ€ 'originaire'.
dunge,duÌ€ngeâ†’ÌŒâ†’ 43Source :SoninkÃ© duÌnkeÌ€ 'originaire'.
duÌ€ngÉ”,duÌ€ngÉ”â†’ÌŒâ†’ 28dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
dungÉ”,duÌ€ngÉ”â†’ÌŒâ†’ 28dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
dungÃ²,duÌ€ngÉ”â†’ÌŒâ†’ 28dÉ”Ì€ngÉ”;dÉ”Ì€ngÉ”n;dÉ”Ì€gÉ”n.
duÌ€ngÉ”na,duÌ€ngÉ”na( dÃ©sir *mental1 )dÉ”Ì€ngÉ”na.
dungÉ”na,duÌ€ngÉ”na( dÃ©sir *mental1 )dÉ”Ì€ngÉ”na.
dungÃ²na,duÌ€ngÉ”na( dÃ©sir *mental1 )dÉ”Ì€ngÉ”na.
duÌnguÌ€ru,duÌnguÌ€ruâ†’ÌŒtuÌnfuÌ€ru.
dunguru,duÌnguÌ€ruâ†’ÌŒtuÌnfuÌ€ru.
duÌniya,duÌniyaâ†’ÌŒâ†’ 18diÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
duniya,duÌniyaâ†’ÌŒâ†’ 18diÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
duÌn-kaÌ€-faÌ,duÌn-kaÌ€-faÌ( manger *infinitif remplir )
dun-ka-fa,duÌn-kaÌ€-faÌ( manger *infinitif remplir )
dunmuya,Dunmuyaâ†’ÌŒDunbiya.Dunbuya;Dumuya.
duÌ€nnenya,duÌ€nnenya( courber *participe rÃ©sultatif *abstractif )duÌ€lenya.
dunnenya,duÌ€nnenya( courber *participe rÃ©sultatif *abstractif )duÌ€lenya.
duÌn-nÌ-fÉ›Ì€,duÌn-nÌ-fÉ›Ì€( manger *je par )
dun-n-fÉ›,duÌn-nÌ-fÉ›Ì€( manger *je par )
dun-n-fÃ¨,duÌn-nÌ-fÉ›Ì€( manger *je par )
duÌnÉ”,DuÌnÉ”â†’ÌŒ
dunÉ”,DuÌnÉ”â†’ÌŒ
dunÃ²,DuÌnÉ”â†’ÌŒ
duÌnta,duÌnta( manger *participe potentiel )
dunta,duÌnta( manger *participe potentiel )
duÌntanya,duÌntanya( concession *privatif *abstractif )vt.
duntanya,duÌntanya( concession *privatif *abstractif )vt.
duÌntulu,duÌntulu( manger huile )
duntulu,duÌntulu( manger huile )
dunu,Dunuâ†’ÌŒ
duÌ€nu,duÌ€nuâ†’ÌŒVoir entrÃ©e principale :duÌ€mu.
dunu,duÌ€nuâ†’ÌŒVoir entrÃ©e principale :duÌ€mu.
duÌnufÉ”la,duÌnufÉ”la( tambour dire *agent permanent )Voir entrÃ©e principale :duÌ€nunfÉ”la.
dunufÉ”la,duÌnufÉ”la( tambour dire *agent permanent )Voir entrÃ©e principale :duÌ€nunfÉ”la.
dunufÃ²la,duÌnufÉ”la( tambour dire *agent permanent )Voir entrÃ©e principale :duÌ€nunfÉ”la.
duÌ€nukaÌ€lan,duÌ€nukaÌ€lanâ†’ÌŒduÌ€nun-kaÌ€la.duÌ€nunkaÌ€la;duÌ€nunkaÌ€lan;doÌ€nikala.
dunukalan,duÌ€nukaÌ€lanâ†’ÌŒduÌ€nun-kaÌ€la.duÌ€nunkaÌ€la;duÌ€nunkaÌ€lan;doÌ€nikala.
duÌ€nun,duÌ€nunâ†’ÌŒâ†’ 101duÌ€nu.
dunun,duÌ€nunâ†’ÌŒâ†’ 101duÌ€nu.
duÌnuÉ²É›,duÌnuÉ²É›â†’ÌŒdiÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
dunuÉ²É›,duÌnuÉ²É›â†’ÌŒdiÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
dununyÃ¨,duÌnuÉ²É›â†’ÌŒdiÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
duÌ€nunfÉ”la,duÌ€nunfÉ”la( tambour dire *agent permanent )duÌnufÉ”la.
dununfÉ”la,duÌ€nunfÉ”la( tambour dire *agent permanent )duÌnufÉ”la.
dununfÃ²la,duÌ€nunfÉ”la( tambour dire *agent permanent )duÌnufÉ”la.
duÌ€nunkaÌ€la,duÌ€nunkaÌ€laâ†’ÌŒduÌ€nun-kaÌ€la.duÌ€nunkaÌ€la;duÌ€nukaÌ€lan;duÌ€nunkaÌ€lan;doÌ€nikala.
dununkala,duÌ€nunkaÌ€laâ†’ÌŒduÌ€nun-kaÌ€la.duÌ€nunkaÌ€la;duÌ€nukaÌ€lan;duÌ€nunkaÌ€lan;doÌ€nikala.
duÌ€nun-kaÌ€la,duÌ€nun-kaÌ€laâ†’ÌŒduÌ€nunkaÌ€la;duÌ€nukaÌ€lan;duÌ€nunkaÌ€lan;doÌ€nikala.
dunun-kala,duÌ€nun-kaÌ€laâ†’ÌŒduÌ€nunkaÌ€la;duÌ€nukaÌ€lan;duÌ€nunkaÌ€lan;doÌ€nikala.
duÌ€nunkaÌ€lan,duÌ€nunkaÌ€lanâ†’ÌŒduÌ€nun-kaÌ€la.duÌ€nunkaÌ€la;duÌ€nukaÌ€lan;doÌ€nikala.
dununkalan,duÌ€nunkaÌ€lanâ†’ÌŒduÌ€nun-kaÌ€la.duÌ€nunkaÌ€la;duÌ€nukaÌ€lan;doÌ€nikala.
duÌ€nunkÉ”rÉ”,duÌ€nunkÉ”rÉ”( tambour dessous )
dununkÉ”rÉ”,duÌ€nunkÉ”rÉ”( tambour dessous )
dununkÃ²rÃ²,duÌ€nunkÉ”rÉ”( tambour dessous )
duÌnuya,duÌnuyaâ†’ÌŒâ†’ 48diÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
dunuya,duÌnuyaâ†’ÌŒâ†’ 48diÌÉ²É›.diÌyÉ›n;jiÌÉ²É›;jyÉ›Ìn;duÌnuÉ²É›;duÌÉ²a;duÌniya;duÌnuya.Source :Ar. dunya:
duÌ€nya,duÌ€nya( profond *abstractif )
dunya,duÌ€nya( profond *abstractif )
dunyo,Dunyoâ†’ÌŒ
dura,Duraâ†’ÌŒ
duÌ€ru,duÌ€ruâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duru,duÌ€ruâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duÌ€rugu,duÌ€ruguâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
durugu,duÌ€ruguâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duÌ€ruku,duÌ€rukuâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duruku,duÌ€rukuâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duÌ€runtu,duÌ€runtuâ†’ÌŒâ†’ 1
duruntu,duÌ€runtuâ†’ÌŒâ†’ 1
duÌ€runu,duÌ€runuâ†’ÌŒvt.duÌ€uru.duÌ€runtu;duÌ€runu.
durunu,duÌ€runuâ†’ÌŒvt.duÌ€uru.duÌ€runtu;duÌ€runu.
duÌ€rusi,duÌ€rusiâ†’ÌŒâ†’ 8vt.Source :ar: dars / durus = Ã©tude(s).
durusi,duÌ€rusiâ†’ÌŒâ†’ 8vt.Source :ar: dars / durus = Ã©tude(s).
duÌrututu,duÌrututuâ†’ÌŒ
durututu,duÌrututuâ†’ÌŒ
duÌsÉ›bÉ›n,duÌsÉ›bÉ›n( concession Ã©crit )
dusÉ›bÉ›n,duÌsÉ›bÉ›n( concession Ã©crit )
dusÃ¨bÃ¨n,duÌsÉ›bÉ›n( concession Ã©crit )
duÌsu,DuÌsuâ†’ÌŒ
dusu,DuÌsuâ†’ÌŒ
duÌ€su,duÌ€suâ†’ÌŒâ†’ 135
duÌ€suba,duÌ€suba( se.fÃ¢cher *augmentatif )
dusuba,duÌ€suba( se.fÃ¢cher *augmentatif )
duÌ€subaya,duÌ€subaya( colÃ©reux [ se.fÃ¢cher *augmentatif ] *abstractif )
dusubaya,duÌ€subaya( colÃ©reux [ se.fÃ¢cher *augmentatif ] *abstractif )
duÌ€subÉ”,duÌ€subÉ”( coeur sortir )
dusubÉ”,duÌ€subÉ”( coeur sortir )
dusubÃ²,duÌ€subÉ”( coeur sortir )
duÌ€sudimi,duÌ€sudimi( coeur souffrance )
dusudimi,duÌ€sudimi( coeur souffrance )
duÌ€sufaga,duÌ€sufaga( coeur tuer )
dusufaga,duÌ€sufaga( coeur tuer )
duÌ€sugÉ›lÉ›nya,duÌ€sugÉ›lÉ›nya( coeur difficile *abstractif )
dusugÉ›lÉ›nya,duÌ€sugÉ›lÉ›nya( coeur difficile *abstractif )
dusugÃ¨lÃ¨nya,duÌ€sugÉ›lÉ›nya( coeur difficile *abstractif )
duÌ€sugonitigi,duÌ€sugonitigi( coeur chaud maÃ®tre )
dusugonitigi,duÌ€sugonitigi( coeur chaud maÃ®tre )
duÌ€suja,duÌ€suja( coeur sÃ©cheresse )
dusuja,duÌ€suja( coeur sÃ©cheresse )
duÌ€sujÉ›lenya,duÌ€sujÉ›lenya( coeur blanc *participe rÃ©sultatif *abstractif )
dusujÉ›lenya,duÌ€sujÉ›lenya( coeur blanc *participe rÃ©sultatif *abstractif )
dusujÃ¨lenya,duÌ€sujÉ›lenya( coeur blanc *participe rÃ©sultatif *abstractif )
duÌ€sukasi,duÌ€sukasi( coeur pleurs )duÌ€sukasiko.
dusukasi,duÌ€sukasi( coeur pleurs )duÌ€sukasiko.
duÌ€sukasibaatÉ”,duÌ€sukasibaatÉ”( chagriner [ coeur pleurer ] *agent occasionnel *statif )
dusukasibaatÉ”,duÌ€sukasibaatÉ”( chagriner [ coeur pleurer ] *agent occasionnel *statif )
dusukasibaatÃ²,duÌ€sukasibaatÉ”( chagriner [ coeur pleurer ] *agent occasionnel *statif )
duÌ€sukasiko,duÌ€sukasiko( coeur pleurs affaire )Voir entrÃ©e principale :duÌ€sukasi.
dusukasiko,duÌ€sukasiko( coeur pleurs affaire )Voir entrÃ©e principale :duÌ€sukasi.
duÌ€sukasimÉ”gÉ”,duÌ€sukasimÉ”gÉ”( chagrin [ coeur pleurs ] homme )
dusukasimÉ”gÉ”,duÌ€sukasimÉ”gÉ”( chagrin [ coeur pleurs ] homme )
dusukasimÃ²gÃ²,duÌ€sukasimÉ”gÉ”( chagrin [ coeur pleurs ] homme )
duÌ€sukolo,duÌ€sukolo( coeur os )
dusukolo,duÌ€sukolo( coeur os )
duÌ€sukun,duÌ€sukun( coeur tÃªte )
dusukun,duÌ€sukun( coeur tÃªte )
duÌ€sukundimi,duÌ€sukundimi( coeur [ coeur tÃªte ] souffrance )
dusukundimi,duÌ€sukundimi( coeur [ coeur tÃªte ] souffrance )
duÌ€sukungÉ›lÉ›ya,duÌ€sukungÉ›lÉ›ya( coeur [ coeur tÃªte ] duretÃ© [ dur *en verbe dynamique ] )
dusukungÉ›lÉ›ya,duÌ€sukungÉ›lÉ›ya( coeur [ coeur tÃªte ] duretÃ© [ dur *en verbe dynamique ] )
dusukungÃ¨lÃ¨ya,duÌ€sukungÉ›lÉ›ya( coeur [ coeur tÃªte ] duretÃ© [ dur *en verbe dynamique ] )
duÌ€sukunjÉ›lenya,duÌ€sukunjÉ›lenya( coeur [ coeur tÃªte ] blanchir *participe rÃ©sultatif *abstractif )
dusukunjÉ›lenya,duÌ€sukunjÉ›lenya( coeur [ coeur tÃªte ] blanchir *participe rÃ©sultatif *abstractif )
dusukunjÃ¨lenya,duÌ€sukunjÉ›lenya( coeur [ coeur tÃªte ] blanchir *participe rÃ©sultatif *abstractif )
duÌ€sukunnakaliya,duÌ€sukunnakaliya( coeur [ coeur tÃªte ] *nom de lieu douleur.aigÃ¼e )
dusukunnakaliya,duÌ€sukunnakaliya( coeur [ coeur tÃªte ] *nom de lieu douleur.aigÃ¼e )
duÌ€sukunnako,duÌ€sukunnako( coeur [ coeur tÃªte ] *nom de lieu affaire )
dusukunnako,duÌ€sukunnako( coeur [ coeur tÃªte ] *nom de lieu affaire )
duÌ€sukunnata,duÌ€sukunnata( coeur [ coeur tÃªte ] *mental2 )
dusukunnata,duÌ€sukunnata( coeur [ coeur tÃªte ] *mental2 )
duÌ€sukunntan,duÌ€sukunntan( coeur [ coeur tÃªte ] *privatif )
dusukunntan,duÌ€sukunntan( coeur [ coeur tÃªte ] *privatif )
duÌ€sukunntanya,duÌ€sukunntanya( coeur [ coeur tÃªte ] *privatif *abstractif )
dusukunntanya,duÌ€sukunntanya( coeur [ coeur tÃªte ] *privatif *abstractif )
duÌ€sukunÉ²ugu,duÌ€sukunÉ²ugu( coeur [ coeur tÃªte ] nausÃ©e )duÌ€sukunÉ²ugun.duÌ€sukunÉ²ugu.
dusukunÉ²ugu,duÌ€sukunÉ²ugu( coeur [ coeur tÃªte ] nausÃ©e )duÌ€sukunÉ²ugun.duÌ€sukunÉ²ugu.
dusukunnyugu,duÌ€sukunÉ²ugu( coeur [ coeur tÃªte ] nausÃ©e )duÌ€sukunÉ²ugun.duÌ€sukunÉ²ugu.
duÌ€sukunÉ²ugun,duÌ€sukunÉ²ugun( coeur [ coeur tÃªte ] nausÃ©e )duÌ€sukunÉ²ugu.
dusukunÉ²ugun,duÌ€sukunÉ²ugun( coeur [ coeur tÃªte ] nausÃ©e )duÌ€sukunÉ²ugu.
dusukunnyugun,duÌ€sukunÉ²ugun( coeur [ coeur tÃªte ] nausÃ©e )duÌ€sukunÉ²ugu.
duÌ€sukunyÉ›rÉ›yÉ›rÉ›,duÌ€sukunyÉ›rÉ›yÉ›rÉ›( coeur [ coeur tÃªte ] trembler )
dusukunyÉ›rÉ›yÉ›rÉ›,duÌ€sukunyÉ›rÉ›yÉ›rÉ›( coeur [ coeur tÃªte ] trembler )
dusukunyÃ¨rÃ¨yÃ¨rÃ¨,duÌ€sukunyÉ›rÉ›yÉ›rÉ›( coeur [ coeur tÃªte ] trembler )
duÌ€sulafiliba,duÌ€sulafiliba( coeur *nom de lieu erreur *augmentatif )
dusulafiliba,duÌ€sulafiliba( coeur *nom de lieu erreur *augmentatif )
duÌ€sulaminkuma,duÌ€sulaminkuma( coeur faire.boire [ *causatif boire ] parole )
dusulaminkuma,duÌ€sulaminkuma( coeur faire.boire [ *causatif boire ] parole )
duÌ€suman,duÌ€suman( coeur *connecteur )
dusuman,duÌ€suman( coeur *connecteur )
duÌ€sumandi,duÌ€sumandi( humeur [ coeur *connecteur ] agrÃ©able )
dusumandi,duÌ€sumandi( humeur [ coeur *connecteur ] agrÃ©able )
duÌ€sumandiya,duÌ€sumandiya( affable [ humeur [ coeur *connecteur ] agrÃ©able ] *abstractif )
dusumandiya,duÌ€sumandiya( affable [ humeur [ coeur *connecteur ] agrÃ©able ] *abstractif )
duÌ€sumango,duÌ€sumango( humeur [ coeur *connecteur ] dÃ©sagrÃ©able )
dusumango,duÌ€sumango( humeur [ coeur *connecteur ] dÃ©sagrÃ©able )
duÌ€sumangoya,duÌ€sumangoya( irascible [ humeur [ coeur *connecteur ] dÃ©sagrÃ©able ] *abstractif )
dusumangoya,duÌ€sumangoya( irascible [ humeur [ coeur *connecteur ] dÃ©sagrÃ©able ] *abstractif )
duÌ€suntan,duÌ€suntan( coeur *privatif )
dusuntan,duÌ€suntan( coeur *privatif )
duÌ€suÉ²ugu,duÌ€suÉ²ugu( coeur nausÃ©e )duÌ€suÉ²ugun.duÌ€suÉ²ugu.
dusuÉ²ugu,duÌ€suÉ²ugu( coeur nausÃ©e )duÌ€suÉ²ugun.duÌ€suÉ²ugu.
dusunyugu,duÌ€suÉ²ugu( coeur nausÃ©e )duÌ€suÉ²ugun.duÌ€suÉ²ugu.
duÌ€suÉ²ugun,duÌ€suÉ²ugun( coeur nausÃ©e )duÌ€suÉ²ugu.
dusuÉ²ugun,duÌ€suÉ²ugun( coeur nausÃ©e )duÌ€suÉ²ugu.
dusunyugun,duÌ€suÉ²ugun( coeur nausÃ©e )duÌ€suÉ²ugu.
duÌ€te,duÌ€teâ†’ÌŒâ†’ 8te;duÌ€tÉ›;juÌ€te;juÌ€tÉ›.
dute,duÌ€teâ†’ÌŒâ†’ 8te;duÌ€tÉ›;juÌ€te;juÌ€tÉ›.
duÌ€tÉ›,duÌ€tÉ›â†’ÌŒduÌ€te.te;duÌ€tÉ›;juÌ€te;juÌ€tÉ›.
dutÉ›,duÌ€tÉ›â†’ÌŒduÌ€te.te;duÌ€tÉ›;juÌ€te;juÌ€tÉ›.
dutÃ¨,duÌ€tÉ›â†’ÌŒduÌ€te.te;duÌ€tÉ›;juÌ€te;juÌ€tÉ›.
duÌ€tebin,duÌ€tebin( thÃ©.vert herbe )diÌtebin;biÌndute.
dutebin,duÌ€tebin( thÃ©.vert herbe )diÌtebin;biÌndute.
duÌtigi,duÌtigi( concession maÃ®tre )
dutigi,duÌtigi( concession maÃ®tre )
duÌ€uli,duÌ€uliâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duuli,duÌ€uliâ†’ÌŒduÌ€uru.duÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duÌumÉ›,"duÌumÉ›â†’ÌŒâ†’ 31â†’n : 3duÌumi.Ar. dawm 'longue durÃ©e, permanence'"
duumÉ›,"duÌumÉ›â†’ÌŒâ†’ 31â†’n : 3duÌumi.Ar. dawm 'longue durÃ©e, permanence'"
duumÃ¨,"duÌumÉ›â†’ÌŒâ†’ 31â†’n : 3duÌumi.Ar. dawm 'longue durÃ©e, permanence'"
duÌumi,"duÌumiâ†’ÌŒâ†’n : 3duÌumÉ›.Source :Ar. dawm 'longue durÃ©e, permanence'."
duumi,"duÌumiâ†’ÌŒâ†’n : 3duÌumÉ›.Source :Ar. dawm 'longue durÃ©e, permanence'."
duÌuru,duÌuruâ†’ÌŒâ†’ 579
duuru,duÌuruâ†’ÌŒâ†’ 579
duÌ€uru,duÌ€uruâ†’ÌŒduÌ€li;duÌ€uli;duÌ€ru;duÌ€ruku;duÌ€rugu.
duÌurunan,duÌurunan( cinq *ordinal )5nan.
duurunan,duÌurunan( cinq *ordinal )5nan.
duÌurunin,duÌurunin( cinq *diminutif )
duurunin,duÌurunin( cinq *diminutif )
duÌ€wa,duÌ€waâ†’ÌŒâ†’ 5duÌ€ga.duÌ€ba;duÌ€fa;duÌ€baa.ar: du`a' = invocation
duwa,duÌ€waâ†’ÌŒâ†’ 5duÌ€ga.duÌ€ba;duÌ€fa;duÌ€baa.ar: du`a' = invocation
duwaÉ²É›,duwaÉ²É›â†’ÌŒâ†’ 2duwayÉ›n.
duwanyÃ¨,duwaÉ²É›â†’ÌŒâ†’ 2duwayÉ›n.
duÌ€wansiÌ,DuÌ€wansiÌâ†’ÌŒSisigo.Voir entrÃ©e principale :Dukansi.Dukansi;Dugansi.(originaires de Wuluma (Nord de Kayes). Forgerons (tagu).)
duwansi,DuÌ€wansiÌâ†’ÌŒSisigo.Voir entrÃ©e principale :Dukansi.Dukansi;Dugansi.(originaires de Wuluma (Nord de Kayes). Forgerons (tagu).)
duÌwanzaÌ€,DuÌwanzaÌ€â†’ÌŒDuÌwazaÌ€;DuÌwazaÌ€n.
duwanza,DuÌwanzaÌ€â†’ÌŒDuÌwazaÌ€;DuÌwazaÌ€n.
duÌ€wawu,duÌ€wawuâ†’ÌŒduÌ€gawu.duÌ€babu;duÌ€wawu.
duwawu,duÌ€wawuâ†’ÌŒduÌ€gawu.duÌ€babu;duÌ€wawu.
duwayÉ›n,duwayÉ›nâ†’ÌŒduwaÉ²É›.duwayÉ›n.
duwayÃ¨n,duwayÉ›nâ†’ÌŒduwaÉ²É›.duwayÉ›n.
duÌwazaÌ€,DuÌwazaÌ€â†’ÌŒDuÌwanzaÌ€.DuÌwazaÌ€n.
duwaza,DuÌwazaÌ€â†’ÌŒDuÌwanzaÌ€.DuÌwazaÌ€n.
duÌwazaÌ€n,DuÌwazaÌ€nâ†’ÌŒDuÌwanzaÌ€.DuÌwazaÌ€.
duwazan,DuÌwazaÌ€nâ†’ÌŒDuÌwanzaÌ€.DuÌwazaÌ€.
dwa,dwaâ†’ÌŒdÉ”ÌgÉ”.lÉ”ÌgÉ”;nÉ”ÌgÉ”;lÉ”ÌgÉ”;dwa;jwa.
dwaÌ,dwaÌâ†’ÌŒdÉ”ÌgÉ”.lÉ”ÌgÉ”;dwaÌ;jwaÌ.
dwa,dwaÌâ†’ÌŒdÉ”ÌgÉ”.lÉ”ÌgÉ”;dwaÌ;jwaÌ.
dwaÌden,dwaÌden( marchÃ© enfant )dÉ”ÌgÉ”den.dwaÌden;jwaÌden.
dwaden,dwaÌden( marchÃ© enfant )dÉ”ÌgÉ”den.dwaÌden;jwaÌden.
dwaÌfurancÉ›,dwaÌfurancÉ›( marchÃ© distance [ distance milieu ] )dÉ”ÌgÉ”furancÉ›.dwaÌfurancÉ›.
dwafurancÉ›,dwaÌfurancÉ›( marchÃ© distance [ distance milieu ] )dÉ”ÌgÉ”furancÉ›.dwaÌfurancÉ›.
dwafurancÃ¨,dwaÌfurancÉ›( marchÃ© distance [ distance milieu ] )dÉ”ÌgÉ”furancÉ›.dwaÌfurancÉ›.
dwaÌkÉ›,dwaÌkÉ›( cadet mÃ¢le )dÉ”ÌgÉ”kÉ›.dwaÌkÉ›;jwaÌkÉ›.
dwakÉ›,dwaÌkÉ›( cadet mÃ¢le )dÉ”ÌgÉ”kÉ›.dwaÌkÉ›;jwaÌkÉ›.
dwakÃ¨,dwaÌkÉ›( cadet mÃ¢le )dÉ”ÌgÉ”kÉ›.dwaÌkÉ›;jwaÌkÉ›.
dwaÌkun,dwaÌkun( marchÃ© tÃªte )dÉ”ÌgÉ”kun.dwaÌkun;jwaÌkun.
dwakun,dwaÌkun( marchÃ© tÃªte )dÉ”ÌgÉ”kun.dwaÌkun;jwaÌkun.
dwaÌmuso,dwaÌmuso( cadet femme )dÉ”ÌgÉ”muso.dwaÌmuso;jwaÌmuso.
dwamuso,dwaÌmuso( cadet femme )dÉ”ÌgÉ”muso.dwaÌmuso;jwaÌmuso.
dwaÌnin,dwaÌnin( cadet *diminutif )dÉ”ÌgÉ”nin.dwaÌnin;jwaÌnin.
dwanin,dwaÌnin( cadet *diminutif )dÉ”ÌgÉ”nin.dwaÌnin;jwaÌnin.
dwaÌÉ²inina,dwaÌÉ²inina( fagot chercher *agent permanent )dÉ”ÌgÉ”É²inina.dwaÌÉ²inina;jwaÌÉ²inina.
dwaÉ²inina,dwaÌÉ²inina( fagot chercher *agent permanent )dÉ”ÌgÉ”É²inina.dwaÌÉ²inina;jwaÌÉ²inina.
dwanyinina,dwaÌÉ²inina( fagot chercher *agent permanent )dÉ”ÌgÉ”É²inina.dwaÌÉ²inina;jwaÌÉ²inina.
dwaÌsiri,dwaÌsiri( fagot lier )dÉ”ÌgÉ”siri.dwaÌsiri;jwaÌsiri.
dwasiri,dwaÌsiri( fagot lier )dÉ”ÌgÉ”siri.dwaÌsiri;jwaÌsiri.
dwaÌya,dwaÌya( Ã©troit *en verbe dynamique )dÉ”ÌgÉ”ya.dwaÌya;jwaÌya.
dwaya,dwaÌya( Ã©troit *en verbe dynamique )dÉ”ÌgÉ”ya.dwaÌya;jwaÌya.
dwaÌyama,dwaÌyama( petitesse [ Ã©troit *en verbe dynamique ] *comme de )dÉ”ÌgÉ”yama.dwaÌyama;jwaÌyama.
dwayama,dwaÌyama( petitesse [ Ã©troit *en verbe dynamique ] *comme de )dÉ”ÌgÉ”yama.dwaÌyama;jwaÌyama.
d',d'â†’ÌŒâ†’n : 10daÌ.d'.

"""

# Expression rÃ©guliÃ¨re pour extraire les composants
pattern = re.compile(
    r"(?P<bambara1>[^,]+),(?P<bambara2>[^\(]+)\( (?P<francais>[^\)]+) \)(?P<transcription1>[^\.]+)\.(?P<transcription2>[^\.]+)\."
)

entries = []
for line in raw_data.strip().split('\n'):
    match = pattern.match(line)
    if match:
        entries.append({
            "bambara_1": match.group("bambara1").strip(),
            "bambara_2": match.group("bambara2").strip(),
            "francais": match.group("francais").strip(),
            "transcription_1": match.group("transcription1").strip(),
            "transcription_2": match.group("transcription2").strip(),
        })

# Export en CSV
output_csv = Path(__file__).resolve().parents[1] / 'data' / 'processed' / 'bambara_clean.csv'
output_csv.parent.mkdir(parents=True, exist_ok=True)
with open(output_csv, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=entries[0].keys())
    writer.writeheader()
    writer.writerows(entries)

print(f"Donnees nettoyees sauvegardees dans '{output_csv}'.")
