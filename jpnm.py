#!/usr/bin/env python
# coding: utf-8
import re

class jpnm:
    def __init__(self):
        self.sjppat="^(([aiueo]h*|[kgnhbmr][aiueo]h*|s[aueo]h*|j[aiuo]h*|t[aieo]|[kmgr]*y[auo]h*|[cs]h[auio]h*|shi|tsu|wa|fu|d[aeo]|z[aueo]h*)n*t*[-' \.]*)+$"
        self.snjpwpat=r"[^n]['-]|[qxv]|[áčçøåÅÇØ]|[^aiueontkh\.][\s$]|nn[\s$]|[bdfghjklmpqrvwxyz][bcdfgjklmpqrtvwxz]|\
[bjr]iao|[bh]ee|[hjmys]oon|[hkg]yu[nk]|[aiueo]nton|[tk]h$|[in]h$|[rsyn][ai]ni$|[sg]uo|[ds]ah$|[ds]eem$|[fy]uan$|\
anike|arirya|ankit|aibo|arien|amara|aisha|akya|abayo|ahoo|azuri|aroo|aushik|adeka|adegu|aer|ahn|ajaka|acha|aitao|aharo|asank|aison|aragon|\
baie|beriu|biran|baum|banjan|bagi|bao|bean|boja|bodo|bogi|biba|bukh|bot$|\
chau|chun|c[^h]|chana|charya|chaita|chitt|choo[ni]|chink|chad|choe|(ch|[bdj])ae|ce|che|\
datta|dayat|dorai|domi|debo|derya|dani|doo|doan|deon|deke|daan$|dat$|eu[in]|eau|eun[gk]|el|erank|engyu|ezra|eet|eugen|\
f[ieo]|giot|gaja|gauen|gopan|gaga|gene|geon|guan|guru|guk|goo|gudo|gyao|hasson|haata|habi|hao|haran$|hoai|hua|hoang|hui[\s$]|hyoji|hojun|hoi|\
ir[ei][yn][ae]|inigo|ingyu|jaro|jau|jade|janna|jas|jaso|jia|jiho|jie[^in]|joko|john|jose|juho|jung|joua|joan|june|kanti|ksh|ksha|kebo|kia|kinni|katerina|ksha$|kenza|ling|\
miha|m[^bdpaiueo]|maa[\s$]|matei|makai|moti|mora|mohan|moari|mohana|muyao|moetes|mason|menon|\
naam|ngyu|natasha|nea|naik|nan[ny]a|nisha|nue|naseri|njiza|narayana|nyuk|nachike|noit[\s$]|neh|nuja|nahon|\
oenka|osonde|oikono|oee|oao|oui|opuri|parat|patt|pant|papi|pere|pine|poo|pou|pika|pak|pita|\
rak[\s$]|reke|ranya|riti|regin|ragan|renren|ryan|raja|rian|ram|rosen|rouse|rohan|roze|rissa|riao|redd|r*[jy]an$|rek$|rabi|\
shikun|sarin|sumit|shaja|sen$|nen$|sek[\s$]|sacha|teoh|iang|roman|shaho|shoo|shiyu|shibo|shiha|saini|shore|shu[ioa]|sundara|shuman|saima|seo[nk]|shan|shai|shaha|sundan|s[^saueoh]|ss*h[^aiuo]|sose|surya|\
tito|tti|tian|tiago|tika|tiwa|tteo|tton|tanya|tonya|tanyu|teimo|t[^taieos\s]|tt*s[^u]|to[rs]o$|uri[\s$]|unang|umaran|unika|uhan|\
warit[\s$]|yutao|yuho|yuni|yunbo|yuan|youn|yanu|yunke|yau|yi|zamani|zeit|zade|zahid|zaa|zeika|zere|z[ea]he"
        self.snjpgpat="\
(([tnhmrwbjz]|(ch|ny|my))*(aa*|ii*|uu*|ee*|oo*)|[GKd]e|Bo|Hai|[TH]ao|Bei|Ku[in]|\
A[ae]*ron|Abayomi|Ajita|Aman|Amanda|Ameya|Aniket|Annan|Anant|Ami[tn]|anchari|Anita|Ankan|Anki|Ankita|Annika|Antoine*|Anuja|anuun|Aran|A[nr]ya|Arun|Aida|Aren|Arezou|Aria|Arie|Arushi|Aryan|Aroon|Ata|\
Bao|Baiyun|Babak|Bee|Beibei|Benaim|Benjamin|Bibit|Bin|Binbin|Bodo|Bojan|Boyu|Botao|Burak|Bukun|Burin|\
Chaehun|Chajin|Chanjin|Chau|Chiara|Chin|\
Da|Dabin|Danni|Darin|Darina|Dakai|Dami[ae]n|Dann*a|Dario|Debora|Depanshu|Deria|Derya|Dohwan|Dominik|Donatien|Dongoh|Doreen|Doron|\
Ebuka|Edo|Erik|Ehsan|Enze|Eshaan|Eugene|Ewa|Eze|Gao|Gene|Guanyu|Gyumin|Gaokuan|Gunawan|Guiyue|Guiyao|\
Ha|Hai|Haechan|Haian|Hakan|Han|Hanat|Hanbin|Hani|Hanan|Hanna|Hannah|Hasan|He|Heiko|Henri|Hemant|Hiba|Ho|Hogun|Hooman|Houman|Hugo|\
Ian|Idoia|Inaki|Inkyu|Imin|Irene|Itai|Isha|\
Jake|Jamie|Jan|Jana|Jane|Janne|Jaron|Jason|Jaya|Jikai|Jina|Jinhe|Jimin|Jihun|Jirak|Jiwan|Jose|Johan|John|Joao|Joko|Joni|Ju|Juan|Junni|Juho|Juhee|Junho|Junhyuk|Jushi|\
Kaan|Kannan|Kanika|Karahan|Karima|K[ai]ran|Kate|Keda|Kenan|Kenneth|Kiana|Ki[ae]n|Kochise|Koushik|Leda|Lorenzo|\
Ma|Maatei|Mateo|Matteo|Madonna|Mainak|Man|Manikanta|Marek|Marion|Masha|Matan|Mateja|Matt|Mayank|Mazen|Masoumeh|Meena|Megan|Meike|Mengu|Menoua|Meshi|Miao|Mihai|Min|Minho*|Minji|Min[jJ]oon|Min[jJ]un*|Minsoo|Minsu|Min[kg]yo|Mu|Mubarak|Moein|Mobina|Mohi|Mohit|Mohsen|Moin|Monika|Moon|Moonsoo|Moran|Mouna|Mugon|Musa|Murat|Muti|\
Na|Naama|Nageen|Namo|Nariman|Neha|Niki|Nikita|Nima|Nimita|Nirat|Nitin|Noah|No[nr]a|Nooshin|Nuno|\
Okan|Onat|Oren|Ori|Oladayo|Osama|Ou|Oya|\
Pere|Pouya|Pu|\
Ramana|Rami|Ranjan|Rauno|Remo|Renshuai|Reuben|Reza|Rezaei|Rishi|Ruben|Rohit|Roi|Rosa|Ruwan|Ruhi|Rui[hn]an|Ryan|\
Sachin|Sage|Sagie|Saket|Sanda|Sania|Saikat|Sandaru|Saman|Samit*|Samitha|Samira|Sarah|Sayan|Sean|Seba|Sek|Semion|Sen|Sha|Shagan|Shaurya|Shasha|Shayak|Shayan|Shai|Shi|Shichao|Shikun|Shirine|Shishira|Shujon|Soomin|Soumita|Su|Sun|Suman|Sumin|Suranjana|Suren|Sunita|Suruchi|\
Taha|Taman|Tan|Tanaya|Tapani|Teresa|TarashaTeodora|\
Udana|Umit|Wa[hi]|\
Yan|Yake|Yani|Yanrui|Yahya|Yangyu|Yao|Yaochu|Yasaman|Yohan|Yujin|Yubo|Youmin|Yohan|Yuanbiao|Yue|Yuhan|Yumin|Yun|Yunji|Yunmo|Yuru|Yunhao|\
Zarena|Zarana|Zeki|Zeno|Z[eu]rui|Zeyu|Zeze)"
        self.snjpfpat="\
(Aakanksha|Achan|Acharya|Adai|Arora|Ahsan|Ahuja|Aksak|Akshara|Amani|Amini|Aminzadeh|Amit|Amin|Aneke|Anson|Antebi|Aran|Ari|Ariyanto|Aryan|Atito|Ayanian|\
Ba|Baiyun|Baka|Bano|Badea|Basaran|Basu|Bianchini|Bilen|Bahadori|Bandara|Bashari|Bauza|Bedayat|Ben|Bennett|Benton|Benjamin|Benson|Bennouna|Bera|Bian|Bianchi|Bin|Birant|Biton|Bok|Boneh|Bouma|Boumaza|Bouman|Bui|\
Chisari|Cha|Chai|Cho[ou]|Ch[iu]|Chiu|Chikina|Chien|Chinbat|\
Dagan|Dao|Desai|Dami[ae]n|Damak|Damaine|Dewan|Do|Dorent|Doshi|Eak|Egiazarian|Emara|Emonet|Erat|Esen|Gani|Gaokuan|Gat|Gia|Gini|Gianchandani|Gu|Gubina|Guha|Guhan|Guedon|\
Ha|Hanan|Hainout|Hariyono|Hakimi|Hait|Hanna|Hansen|Heidari|Himayat|Huh|Hui|Huo|Ho|I[en]|Imani|Inan|Inie|Inza|\
Jagadeesan|Jahani|Jain|Jaipuria|Jamnik|Janda|Jansen|Jayasuriya|Juge|Joe|John|Johnson|Joo|Joshi|Ju|Junge|Juan|\
Kao|Kahn|Kahnsari|Karimi|Kate|Kazan|Kazemi|Kee|Keen|Kejun|Keshishian|Khurana|Ki|Kiani|Kijak|Kim|Kishore|Koren|Koo|Kunze|Kumar|Kujawa|Kumari|Kumawat|Koishigarina|Laina|Lao|\
Ma|Madan|Maiya|Maman|Matei|Mania|Mangoubi|Maniat|Manko|Mannone|Manzanera|Masera|Mason|Mansoori|Masoomi|Mayo|Mazaheri|Menna|Mi|Min|Minu|Mingyu|Miolane|Miranda|Memari|Me[no]|Mohan|Mou|Mok|Moniri|Monti|Monteiro|Moore|Mozeika|Munaro|Munjiza|\
Na|Nabizadeh|Narayan|Narayanan|Neeman|Nayak|Nabi|Naik|Narain|Natarajan|Naowarat|Nauta|Nezakati|Nichani|Niu|Nizan|Neumann|Ngo|Noh|Nona|Noronha|Nowara|\
Ochoa|Oh|Ohana|Omena|Osea|Oza|Pai|Pajarinen|Pan|Parekh|Pateraki|Pei|Pepik|Podee|Popa|Poranne|Pore|Poria|Potapenko|Potechin|Pu|Puri|\
R[au]|Rai|Raja|Rajan|Rajawat|Rakhsha|Ramamohanarao|Ramyaa|Ran|Rana|Rane|Rau|Raket|Rakshit|Rattani|Razazadeh|Razaei|Razani|Reu|Rezaei|Rohani|Rehn|Rege|Reinke|Ren|Riba|Ridao|Roh|Rouhani|Rozen|Ruta|Rub[ie]n|Ryu|\
Sabo|Sah|Sahai|Sahin|Saria|Sai|Saikin|Saporito|Saenko|Saha|Sain|Saini|Saman[oi]|Samangouei|Samanta|Samara.+?|Saket|Sani|Saran|Sarawagi|Shabanian|Shah|Shakeri|Shayani|Shi|Shin|Shinde|Shinn|Shou|Shoaran|Soeteman|Son|Sohn|Somani|Souza|Suh|Sukan|Sundararaman|Suri|Susan|Suin|\
Tandon|Tasan|Tenison|Tie|Tiwari|Tonekaboni|Tonekabori|Tsui|\
Uban|Ure|Wanchoo|Watson|Yaesoubi|Yogatama|Yoran|Yu[eh]|Yu[ae]n|\
Zada|Zabih|Zadeh|Zaharia|Zontak|Zou|Zorin|Zuena|\
(Ch|Sh|[YSHFOLGMB])[uo]|[YSHFOLGMKZ]e|[EH]o|An|([TYHGW]|[BDL]|Shu)ai|[BGHYMR]ao|([YRG]u|Ch|[LYHTWGNM])an|[BNJ]i|Jia|[JM]iao|[GS]ui|[YS]un|[KGZ]uo|[LM]ei|Heo|[YH]ou|Choi|Yoo|Yoon)"
        self.snjpname=r"Ren Nie|Dan Nie|Jin Jin|Ran Tao|Shu Teo|Ran Ben|Yuhe Jin|Jin Tao|Yu Tao|Jan Kotera|Ken Mai|Meina Kan|Jinko Kanno|Rui Tao|Ao Jin|Jun Dan|Rina Kumari|Jun Jin|Rui Ai|Rui Jin|\
Ana Maria Tome|Shu Tao|Jinrui Gou|Taiyu Ban|Miru Jun|Yu Jin|Jun Nie|Jun Ai|An Mai|Hai Jin|Ho Tin Ko|Yohan Jo|TAN Kun|Rinyoichi Takezoe|OU Dan|Tao Dan|Dan Ben Ami|Rui Nie"
        self.snjppat="^"+self.snjpgpat+r"\s|\s"+self.snjpfpat+"$|"+self.snjpname 
        self.dlm=r",\s"

    def isJPlike(self,name,flg):
        ret = False

        if re.search(self.sjppat,name,flags=re.IGNORECASE):# jp-like name
            if flg:
                print('a')
            if not re.search(self.snjpwpat,name,flags=re.IGNORECASE):#non-jp-like
                if flg:
                    print('b')
                ret = True

        return ret

    def isJPgiven(self,name):
        ret = False
        if re.search(self.sjppat,name,flags=re.IGNORECASE):
            if not re.search(self.snjpwpat,name,flags=re.IGNORECASE):
                if not re.search('^'+self.snjpgpat+'$',name,flags=re.IGNORECASE):
                    ret = True
        return ret
    
    def isJPfamily(self,name):
        ret = False
        if re.search(self.sjppat,name,flags=re.IGNORECASE):
            if not re.search(self.snjpwpat,name,flags=re.IGNORECASE):
                if not re.search('^'+self.snjpfpat+'$',name,flags=re.IGNORECASE):
                    ret = True
        return ret
        
    def isJPname(self,name):
        ret = False
        if not re.search('^'+self.snjpname+'$',name,flags=re.IGNORECASE):
            ret = True
        return ret

    def check(self,au,verbose):
        if verbose:
            print(au)
        if self.isJPlike(au,verbose):
            if verbose:
                print('ok1')
            aus = re.split(r'\s',au)
            if verbose:
                print(len(aus))
            if len(aus) == 2:
                if self.isJPgiven(aus[0]):
                    if verbose:
                        print('ok2_1')
                    if self.isJPfamily(aus[1]):
                        if verbose:
                            print('ok2_2')
                        if self.isJPname(au):
                            if verbose:
                                print('ok2_3')
                            return True
            elif len(aus) == 3:
                if self.isJPgiven(aus[0]):
                    if verbose:
                        print('ok3_1')
                    if self.isJPfamily(aus[2]):
                        if verbose:
                            print('ok3_2')
                        if self.isJPname(au):
                            if verbose:
                                print('ok3_3')
                            return True
        return False
