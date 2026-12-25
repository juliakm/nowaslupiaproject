"""Source of truth for the people table. Writes people.csv and people.json."""
import csv, json, re
A="KR8"; B="KR1"
# year, record, journal page, person, [second person] ; person = surname|given|age|father|mother|place ; spouse text when only one is local
M=[
(1836,3,A,21,"Rotsztajn|Jakob (widower)|46|Chaskiel|Marja|S","Jursztajn?|Chaja|40|Michel|Sura|S"),
(1836,9,A,21,"Anner|Andzel|24|Andzel|Czarna Abramow|S",">Chaja Sora Gutman, Opatów"),
(1837,37,A,22,"Ranfogiel|Moszek|21|Nachym|Dwojra|N","Zejfman|Mindlja|18|Moszek|Chaj|N"),
(1838,4,A,22,"Eychorn|Rusia|22|Eycher|Itta Szmulow|N",">Wolf Rozenblum, Opatów"),
(1838,15,A,22,"Waldman|Etta|18|Wolf|Bluma|S",">Moszek Wajman, Opatów"),
(1839,17,A,23,"Lewkow|Marja|18|Lewek|Laj|S",">Moszek Dreliel, Opatów"),
(1839,19,A,23,"Joskowicz|Nacha|20|Lewek|Laj|N",">Mordka Ber Herszkowicz, Raków"),
(1841,9,A,24,"Joskowicz|Abraham (widower)|30|Josek|Sura Izraelow|N",">Sura Abramow, Opatów"),
(1841,21,A,24,"Rubinsztajn|Abram Moszek|20|Josek|Chana|N","Goldman|Gitlja|19|Szaja|Dobra|N"),
(1842,6,A,24,"Wejsblat|Pinkwas|20|Szaja|Chai|S","Blausztajn|Hindla Ruchlja|18|Moszek|Judla|S"),
(1842,24,A,25,"Gutwilen|Scula?|22|Jakob|Dobra|S",">Szlama Mordkowicz, Łagów"),
(1842,26,A,25,"Herszkowicz|Fajwel|24|Hercyk|Estera Aronow|N",">Estera Rotfogiel, Opatów"),
(1843,1,A,25,"Klajnberg|Czarna|20|Majer|Laj|C",">Izrael Sztajnfarb, Opatów"),
(1843,2,A,25,"Zysmanowicz|Beinisz|28|Zysman|Cypa Andzlow|S","(surname not recorded)|Sora Gitlja|22|Kelman|Golda Jakobow|N"),
(1843,3,A,25,"Blausztajn|Bajla|19|Dawid|Perla|S",">Fiszel Wajnsztok, Łagów"),
(1843,22,A,26,"Blausztajn|Joel|22|Dawid|Perla|N",">Rochla Wajnczelbaum"),
(1844,5,A,26,"Fajwelowicz|Nuta Moszek|23|Izrael Jakob|Chana|N","Wajnsztok|Cyrla|23|Dawid|Mindlja|N"),
(1844,8,A,26,"Ickowicz|Perla|23|Josek|Cypa Zelikow|N",">Judka Jakubowicz, Huta"),
(1845,1,A,27,"Wajngarten|Moszek|29|Lemek|Lai|N","Herskow|Rywka|30|Herska|Royza|N"),
(1845,4,A,27,"Frochtman|Gliklja|18|Abram|Cyrla|O",">Josek Majer Fridland, Opatów"),
(1846,17,A,28,"Rotfogiel|Nachman Dawid|22|Lejzor|Majtla|S","Frochtman|Etla|17|Abram|Cyrla|O"),
(1848,4,A,29,"Herszhoren|Gitlja|22|Szmelka|Ryfka|N",">Lejbus Hesz Herszenhorn, Opatów"),
(1848,9,A,29,"Wejsdorf|Nussyn|38|Jonas|Gitlja|N",">Rywka Nissenbaum"),
(1849,12,A,30,"Blusztajn|Perlja|19|Moszek|Adla|N",">Nuchym Ermyng, Opatów"),
(1850,12,A,31,"Rozen|Dawid (widower)|40|Icek|Cyrla Rywka Rozencwajg|N","Binsztok|Szprinca (widow)|30|Chersz|Fajga Kierszenbaum|N"),
(1850,19,A,31,"Gutwilen|Hawa Janklow|20|Jakob|Dobra|N",">Manel Frydman"),
(1850,26,A,31,"Ejdelman|Ruchlja|20|Benjumin|Sura Rywka|S",">Nuta Fojgielman"),
(1850,28,A,32,"Hefter|Majer|22|Jakob|Itta Laja|N",">Perlja Grinberg, Opatów"),
(1852,1,A,33,"Herszhorn|Zysman|24|Chersz|Sura|N","Weisbart|Chana|22|Zelig|Szejwa|N"),
(1852,10,A,33,"Katz|Mordka|29|Icek|Marja|S",">Cylka Cukier"),
(1852,26,A,34,"Klajnberg|Moszek|19|Szlama|Sura|S","Hejnig|Fajga|17|Pinkwas|Haia|S"),
(1853,2,A,34,"Fruchtman|Perlja|18|Abram|Cyrla|O",">Lejba Cwirn, Opatów"),
(1853,3,A,34,"Blusztajn|Josek Dawid|18|Moszek|Adla|S","Finkielsztajn|Sura Brandla|17|Zanwel|Marja|S"),
(1853,7,A,34,"Helfant|Chana|18|Jakub|Blima|N",">Mendel Glazer, Opatów"),
(1853,12,A,34,"Katz|Laja|19|Icek|Marja|T",">Majer Wajnperl, Ostrowiec"),
(1853,16,A,34,"Rotsztajn|Dawid|18|Abram Hersz|Szajndla Lai|S","Blusztajn|Rojza|17|Moszek|Adla|S"),
(1853,17,A,34,"Rozencwajg|Estera|18|Szmelka|Rywa|S",">Szlama Kornwasser, Ostrowiec"),
(1854,16,A,35,"Buchbinder|Izrael|32|Jakob|Hai Sura|N","Joskowicz|Mindlja|21|Josek|Kajla|S"),
(1856,4,B,42,"Klajnberg|Manes (widower)|22|Szlama|Cerka|N","Klajnberg|Jenta|19|Majer|Leia|T"),
(1856,18,B,42,"Rotfogiel|Dawid (widower)|38||Majtla|T","Kammacher|Gitla|18|Joska|Ryfka Bajla|N"),
(1856,30,B,43,"Blusztejn|Cyrla|16|Pinkwas|Chaja|N",">Izrael Kirszner, Opatów"),
(1856,35,B,43,"Wejsburt|Lejb|19|Zelik|Szejna|T",">Laja Zajfman"),
(1857,17,B,44,"Rolfogiel|Pinkwas|18|Leibus|Ruchla|N","Frachman|Hawa|16|Abram|Cyrla|V:Trzesanka?"),
(1857,20,B,44,"Rolman|Dawid|22|Hersz|Laja|T","Zajfman|Rywka|17|Berk|Hinda|N"),
(1858,21,B,45,"Zaifman|Berek (widower)|42|Moszka?|Haia|N","Blausztejn|Ruchla (widow)|36|Jck|Haia|N"),
(1858,24,B,45,"Grobsztajn|Leibusz|24|Szmul Mindlowicz|Cyrla|V:Baszowice","Sadawski|Laja|22|Herszka|Faicza|V:Baszowice"),
(1859,15,B,47,"Frochtman|Majer|22|Abram|Cyrla|V:Trzezanka, gm. Baszowice",">Gitla Sztein, Zbelutka"),
(1859,18,B,47,"Cukier|Nacha|19|Nuta|Tyla|N",">Wolf Izrael Nagiel, Ostrowiec"),
(1859,22,B,47,"Hejnik|Josek|19|Pinkwas|Haia|N",">Sosia Kotlarz, Łagów"),
(1859,30,B,47,"Gutwillen|Hersz|18|Szlama|Bajla|N",">Etla Blusztein"),
(1860,3,B,48,"Rolnik|Cypojra|21|Leibus|Szandla|T",">Herszek Szerman, Ostrowiec"),
(1860,6,B,48,"Blusztein|Izral|18|Manes|Ejdla|V:gm. Baszowice",">Brandla Rozenberg"),
(1860,12,B,48,"Rozencwajg|Kielman Josek|19|Dawid Jckowicz|Marya|N",">Sura Etla Rozenblat, Klimontów"),
(1860,25,B,48,"Bekier or Piekarz|Marya|19|Andzl|Haia Sura|N",">a man named Leferman"),
(1860,26,B,48,"Alter or Hefter|Mendl|21|Jakob|Bluma|N",">Cywia Rajzla Szulinajster, Opatów"),
(1861,13,B,49,"Rotsztein|Marya Glikla|18|Abram|Szandla Laja|N",">Matys Fajnkochen"),
(1861,14,B,49,"Gutwilen|Herszek|35|Dawid|Ester|N",">Sura Zemel, Raków"),
(1861,20,B,50,"Frochtman|Etla|24|Herszl|Laia|N",">Wolf Cwejgman, Raków"),
(1862,4,B,51,"Manes or Blusztein|Leibusz|20|Manes|Ejdla|V:Wola Milanowski","Frochtman|Jenta|23|Szmul|Cyrla|V:Baszowice"),
(1862,5,B,51,"Finkielsztein|Abram Jcek|21|Zelman or Zanwel|Marya|N",">Zypa Frejdas, Ostrowiec"),
(1862,23,B,51,"Hajblum|Hercyk|21|Jck|Ryfka|V:Jeziorka",">Haja Szandla Salamonowicz"),
(1862,28,B,51,"Frachtman|Czarna|18|Abram|Cyrla|V:Trzcianka",">Jcek Szmulowicz"),
(1862,37,B,52,"Kohen|Sura Rywka|18|Rachmil|Itta|V:Jeziorko",">Jankl Laufer"),
(1862,48,B,52,"Blusztein|Marya|17|Pinkwas|Haia|N",">Dawid Mosiek Grinbaum"),
(1862,51,B,52,"Blusztein|Hana|18|Manes|Ajdla|V:Trzczanka",">Szaja Goldgrob"),
(1862,53,B,52,"Gutwillen|Ester Marja|19|Szlama|Bajla|N",">Leib Wolf Szpigiel, Łagów"),
(1862,56,B,52,"Frochtman|Bajla|17|Dawid|Szandla|T",">Jankel Jck Nisker"),
]
PL={"N":"Słupia Nowa","S":"Słupia (Nowa or Stara not stated)","T":"Stara Słupia, the neighboring village","C":"“Chelm, Słupia”","O":"Opatów; same parents as the Trzcianka family"}
rows=[]
def isfr(s): return bool(re.match(r"Fr[ou]cht|Frach",s))
for y,n,src,pg,*pp in M:
    ps=[p.split("|") for p in pp if not p.startswith(">")]; ext=[p[1:] for p in pp if p.startswith(">")]
    for i,(sn,gn,age,fa,mo,pl) in enumerate(ps):
        sp=ext[0] if ext else f"{re.sub(r' .wid.*','',ps[1-i][1])} {ps[1-i][0]}"
        place=PL.get(pl) or pl[2:]+" (nearby village)"
        rows.append(dict(name=f"{sn}, {gn}",born=f"about {y-int(age)}",family=f"Parents: {' and '.join(x for x in (fa,mo) if x)}. Married {sp}.",
          known=f"Married at {age}, registered in Opatów in {y}. Place given: {place}.",group="1800s",fr=isfr(sn),src=src,ref=f"p. {pg}, {y} no. {n}"))
def P(name,born,family,known,group,src,ref="",fr=False): rows.append(dict(name=name,born=born,family=family,known=known,group=group,fr=fr,src=src,ref=ref))
for r in rows:
    if r["name"]=="Frochtman, Etla" and "Herszl and Laia" in r["family"]: r["known"]+=" Probably a sister of Israel Frochtman, whose parents were Herscheh and Laja."
P("Frochtman, Israel","1843","Parents: Herscheh and Laja. Married Sosia Mandel, Opatów, 6 July 1864. Father of David.","Born in Nowa Słupia.","1800s","FAM","marriage certificate, Kielce",True)
P("Frochtman, Sosia, born Mandel","1845","Parents: Majer and Prywa Mandel of Łagów. Mother of David.","Married into Nowa Słupia in 1864. Stayed in Poland after David left.","1800s","FAM","marriage certificate, Kielce",True)
P("Fruchtman, David","26 January 1869","Parents: Israel and Sosia Frochtman.","Born in Nowa Słupia. Reached Ellis Island on 20 December 1913 and settled in Los Angeles.","1800s","FAM","birth certificate; ship manifest",True)
P("Fruchtman, Hershel Harry","23 May 1895","","Born in Nowa Słupia; children born in New York. Died 1962. From a family tree posted by users, not checked against a record.","1800s","GENI","",True)
P("Hercyk, Efroim","","Cousin of Yitzchak Meir Alter, founder of Ger Hasidism.","The town’s first rabbi, some time after 1858.","1800s","WIKI")
Z="Between the wars"
P("Dychtwald, Wolf Dawid","1 October 1881, Wodzisław","Father: Symcha Binem. Mother born Rozenberg. Wife and eight children.","Rabbi of the town from 7 January 1923. Lost his house and manuscripts in the fire of 30 September 1929. Still rabbi in 1939.",Z,"SZT")
P("Klajnert, Abram","","","President of the community board, 1925–1926.",Z,"SZT")
P("Drelich, Herszla","","","President of the community board after Klajnert.",Z,"SZT")
P("Zielony, Jakub","","","Secretary of the community board.",Z,"SZT")
P("Finkielsztajn, Szmul","","","Barber, aged 34 when listed on the town’s committee on illegal crafts. A cashier of the board has the same name.",Z,"SZT")
P("Dyzenchaus, Josek","","","Tailor, aged 53 when listed on the same committee.",Z,"SZT")
P("Rozenberg, Luzer","","","Cashier of the community board, July 1928.",Z,"SZT")
P("Szwarcberg, Jakub","","","Secretary of the community board, July 1928.",Z,"SZT")
P("Glass, Irvine","","Father of the translator Vivian Glass Felsen.","Born in Słupia Nowa and left in 1930. Later a professor.",Z,"KR5","p. 28")
P("Boymelgreen, Miriam Nachuma, born Hertzog","","Wife of Eli Majlech. Her grandfather was the town’s rabbi.","Born in the town. Helped run the family dry goods store. Died about 1930.",Z,"BAUM","tape 1")
W="Holocaust"
P("Klajner, Mordka","","Brother: Jakob.","President of the community board in July 1928. Probably the “Morka Klein” whom Fred Baum names as wartime president, arrested with the other Jewish leaders and sent to Auschwitz.",W,"SZT+BAUM")
P("Klein (Klajner), Jakob","","Brother: Mordka.","Jewish leader arrested at a meeting called by the SS and sent to Auschwitz.",W,"BAUM","tape 2")
P("Sobkewer, Berl","","Son of a rabbi in Kielce.","Jewish leader arrested and sent to Auschwitz.",W,"BAUM","tape 2")
P("Markowicz, Nachum Leb","","","Jewish leader named by Baum among those arrested.",W,"BAUM","tape 2")
P("Zilberman, Chil","","","Jewish leader named by Baum among those arrested.",W,"BAUM","tape 2")
P("Gutwill, David","","","Jewish leader named by Baum among those arrested. Gutwilen families appear in the town from 1842.",W,"BAUM","tape 2")
P("Waicmen, Ezik","","Uncle of Fred Baum.","Escaped the leaders’ arrest because he was being held in Kielce. Later deported with the others.",W,"BAUM","tape 2")
P("Frochtmann, Herschel","","Relation to David Fruchtman’s family not known.","Baum remembers him as an educated young man “in our city” who fought the Germans and was shot by the Polish underground close to liberation. Baum had also lived in Starachowice, so the town is not certain.",W,"BAUM","tape 1",True)
P("Kozieniczki, Haskie","","","Named by Baum with Herschel Frochtmann; same account of his death. The surname Kozenicki appears in the town’s Jewish registers.",W,"BAUM","tape 1")
P("Baum, Fred (Efraim Dovid Boymelgreen)","1 October 1921","Parents: Eli Majlech and Miriam Nachuma. One younger brother.","Born in Słupia Nowa. Survived Starachowice, Auschwitz-Birkenau, Buna, Mauthausen and Bergen-Belsen. Interviewed in San Francisco in 1991.",W,"BAUM")
P("Boymelgreen, Eli Majlech","","Husband of Miriam Nachuma. Two sons.","Kept a dry goods store in the town, later in business in Starachowice. Died at Birkenau around January 1945.",W,"BAUM")
P("Boymelgreen (Fred Baum’s younger brother)","","Parents: Eli Majlech and Miriam Nachuma.","Survived, and later emigrated to the United States. Not named in the interview summary.",W,"BAUM")
P("Zilberman, Szmul (“Siachne Byk”)","","","Handed over as the richest man in the ghetto. Tied by the neck to a wagon, made to run to Bieliny, and killed there.",W,"SZT")
P("Kałma (surname not recorded)","","","Killed on a path near Wólka for leaving the ghetto.",W,"SZT")
P("Kestenberg, Szja","","Wife: Rivka. Five children.","Food wholesaler, community leader, and founder of the Beit Ya’akov girls’ school and a homeless shelter. Arrested in 1941 and killed at Auschwitz.",W,"KES")
P("Kestenberg, Rivka, born Silverman","","Parents: Shmuel and Luba. Wife of Szja.","Murdered at Treblinka, October 1942.",W,"KES")
P("Kestenberg, Hanka","21 January 1924","Parents: Szja and Rivka.","Survived. Married Szmul Flamenbaum of Bodzentyn and moved to Buenos Aires. Probably the Ana Flaumembaum who recorded a Shoah Foundation testimony.",W,"KES")
P("Kestenberg, Mirka (Marian Miklin)","1 July 1925","Parents: Szja and Rivka.","Survived Starachowice and Auschwitz-Birkenau; escaped from a train in 1945. Moved to Denver.",W,"KES")
P("Kestenberg, Sima","9 May 1927","Parents: Szja and Rivka.","Survived; freed at Gunskirchen on 6 May 1945. Moved to Paraguay.",W,"KES")
P("Kestenberg, Yekhiel","1931","Parents: Szja and Rivka.","Murdered at Treblinka, October 1942.",W,"KES")
P("Kestenberg, Meir","1936","Parents: Szja and Rivka.","Murdered at Treblinka, October 1942.",W,"KES")
P("Silverman, Shmuel","","Wife: Luba. Father of Rivka Kestenberg.","Murdered at Treblinka, October 1942, as were five uncles of the Kestenberg children and their families, who are not named.",W,"KES")
P("Silverman, Luba","","Husband: Shmuel. Mother of Rivka Kestenberg.","Murdered at Treblinka, October 1942.",W,"KES")
P("Organek, Dawid","1884, Łagów","Parents: Aharon Tzvi and Khava Sara. Wife: Chawa.","Lived in Łódź. A Yad Vashem Page of Testimony gives Słupia Nowa as his place of death.",W,"KR5","p. 15")
SRC={
"KR8":("Kielce-Radom SIG Journal 8:1","https://jri-poland.org/wp-content/uploads/2022/05/Kielce-Radom-Journal_Vol-8-No-1_Winter-2004.pdf"),
"KR1":("Kielce-Radom SIG Journal 1:4","https://jri-poland.org/wp-content/uploads/2022/05/Kielce-Radom-Journal_Vol-1-No-4_Autumn-1997.pdf"),
"KR5":("Kielce-Radom SIG Journal 5",""),
"FAM":("Family documents",""),
"GENI":("Geni","https://www.geni.com/people/Hershel-Fruchtman/6000000028208199116"),
"WIKI":("Wikipedia","https://en.wikipedia.org/wiki/Nowa_S%C5%82upia"),
"SZT":("Virtual Shtetl","https://sztetl.org.pl/en/towns/n/693-nowa-slupia/99-history/137746-history-of-community"),
"BAUM":("Fred Baum interview, USHMM","https://collections.ushmm.org/search/catalog/irn508205"),
"SZT+BAUM":("Virtual Shtetl; Fred Baum interview","https://sztetl.org.pl/en/towns/n/693-nowa-slupia/99-history/137746-history-of-community"),
"KES":("Miklin collection, USHMM","https://collections.ushmm.org/search/catalog/irn520982")}
U2="https://jri-poland.org/wp-content/uploads/2022/05/Kielce-Radom-Journal_Vol-5-No-%s.pdf"
for r in rows:
    t,u=SRC[r.pop("src")]
    if "SIG Journal 5" in t: t,u=("Kielce-Radom SIG Journal 5:3",U2%"3_Summer-2001") if r["ref"]=="p. 15" else ("Kielce-Radom SIG Journal 5:2",U2%"2_Spring-2001")
    r["source"]=t+(", "+r["ref"] if r["ref"] else ""); r["url"]=u; del r["ref"]
if __name__=="__main__":
    from collections import Counter
    json.dump(rows,open("research/people.json","w"),ensure_ascii=False,indent=0)
    with open("research/people.csv","w",newline="") as f:
        w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
    print(len(rows),Counter(r["group"] for r in rows),"Frochtman",sum(r["fr"] for r in rows),[n for n,c in Counter(r["name"] for r in rows).items() if c>1])
