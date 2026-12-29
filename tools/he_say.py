# 27 Dec 2026 (heard by Stéphane: "kal" for כל). A qamats katan is written like the vowel a, and the voice guesses. In the text sent to the voice these words
# are respelled so that only "o" can be read; the text on the site and the key of the recording stay as they are (manifest).
import re
P='\u0591-\u05c7';PRE='((?<![\u05d0-\u05ea'+P+'])(?:[\u05d5\u05d4\u05d1\u05dc\u05de\u05db\u05e9]['+P+']*){0,3})';END='(?![\u05d0-\u05ea'+P+'])'
KOL=re.compile(PRE+'\u05db([\u05bc]?)\u05b8([\u05bc]?)\u05dc'+END)
# words with o in the first syllable (one-syllable prefixes allowed before them): letters without points of the word as we write it
O='תכנית תכניות תכניותיו חפשי חפשיים חפשית חמרי אמנם אפנה אפנתי אפנות אבדן קרבן קרבנות חכמה עצמתי עצמתית אזניות אזני אזניים אזנים גלמי גלמיים נהלי פעלי שרשי בטנים מתניים מתנים טהרה צהריים צהרים צהרי גפרית נכרית גלית דרבן טפסי חדשי קדשי קדשו ערלה אהלי אניה עניי ארכו רחבו גדלו קצרו עצמה'.split()
bare=lambda s:re.sub('['+P+']','',s)
T=re.compile('[\u05d0-\u05ea]['+P+'\u05d0-\u05ea]*')
AMB={'עצמה','ארכו','רחבו','גדלו','קצרו','עניי','אניה'}   # also verbs with a: left alone
def word(m):
    w=m.group(0);b=bare(w)
    for n in range(0,4):
        if b[n:] in O and b[n:] not in AMB and all(c in 'והבלמכש' for c in b[:n]):
            C=re.findall('[\u05d0-\u05ea]['+P+']*',w);x=C[n]
            if '\u05b8' in x or '\u05c7' in x:C[n]=x.replace('\u05b8','').replace('\u05c7','')+'ו\u05b9';return ''.join(C)
    return w
# 28 Dec 2026 (heard by Stéphane: "lemakhorat", "odam", "arneq"): a qamats before a hataf qamats is always o; two words the voice gets wrong
HQ=re.compile('([\u05d0-\u05ea])([\u05bc\u05c1\u05c2]?)\u05b8([\u05bc]?)(?=[\u05d0-\u05ea]\u05b3)');FIX=[('אָדָם','אַדָם'),('אָדָֽם','אַדָם'),('אַרְנָק','אַרְנַק'),('עָצְמָה','עוֹצְמָה'),('יָפְיָהּ','יוֹפְיָהּ')]
def say(t):
    t=HQ.sub(lambda m:m[1]+m[2]+m[3]+'ו\u05b9',t)
    for a,b in FIX:t=t.replace(a,b)
    t=KOL.sub(lambda m:m[1]+'כֹּל' if (m[2] or m[3]) else m[1]+'כֹל',t)
    return T.sub(word,t)
if __name__=='__main__':
    for x in('הוּא כָּל כָּךְ יָפֶה, בְּכָל זֹאת וְכָל הַכָּבוֹד','מַאֲכָל בַּהֵיכָל','אַחֲרֵי הַצָּהֳרַיִם הַתָּכְנִית חָכְמָה'):print(say(x))
