import re
K={(73, 1): ('男（兩處）。維基文庫和1980年整理本作「勇」；2014年整理本印作「男」，讀作「勇」。今印「男」，同第六十七章。', 'Reading: 男 (twice). Wikisource and the 1980 edition have 勇; the 2014 edition prints 男 and reads it as 勇. We print 男, as in chapter 67.'), (73, 4): ('𧙔𧙔。維基文庫作「恢」加重複號；1980年和2014年兩種整理本都作「𧙔」加重複號，2014年讀作「恢恢」。今從兩種整理本的字形。', 'Reading: 𧙔𧙔. Wikisource has 恢 with the repeat mark; the 1980 and 2014 editions both have 𧙔 with the mark, and 2014 reads it as 恢恢. We print the form in the two editions.'), (74, 1): ('䂂。維基文庫作「懼」；1980年和2014年兩種整理本都作「䂂」，讀作「懼」；帛書照片上左邊的「目」清楚。「且」字後面抄寫的人寫錯了一個字，塗掉了，2014年整理本說是「畏」，今不印。', 'Reading: 䂂. Wikisource has 懼; the 1980 and 2014 editions both have 䂂, read as 懼; on the silk photograph the 目 on the left is clear. After 且 the scribe wrote a wrong character and blotted it out, 畏 according to the 2014 edition; it is not printed.'), (75, 1): ('𨁑。維基文庫作「稅」；1980年和2014年兩種整理本都作「𨁑」。1980年讀作「稅」，又說或許是「術」；2014年認為讀「隧」較好。今印「𨁑」，暫讀作「稅」。', 'Reading: 𨁑. Wikisource has 稅; the 1980 and 2014 editions both have 𨁑. The 1980 edition reads it as 稅, or possibly 術; the 2014 edition prefers 隧. We print 𨁑 and for now read it as 稅.'), (76, 1): ('恆、椊、𣒞。「恆」：1980年和2014年兩種整理本都作左「骨」右「恆」的一個字，字書沒有，電腦也打不出來；維基文庫作「恆」，今暫印「恆」，存疑。「椊」：維基文庫作「脆」；兩種整理本都作「椊」，讀作「脆」。「𣒞」：維基文庫作「桔」；兩種整理本都作「𣒞」，讀作「枯」。', 'Readings: 恆, 椊, 𣒞. 恆: the 1980 and 2014 editions both have a character with 骨 on the left and 恆 on the right, which is in no dictionary and cannot be typed; Wikisource has 恆, and we print that for now, as uncertain. 椊: Wikisource has 脆; both editions have 椊, read as 脆. 𣒞: Wikisource has 桔; both editions have 𣒞, read as 枯.'), (77, 3): ('者（「奉於天」後面）。維基文庫作「之」；1980年和2014年兩種整理本都作「者」，帛書照片上也很清楚。今作「者」。', 'Reading: 者 (after 奉於天). Wikisource has 之; the 1980 and 2014 editions both have 者, and it is clear on the silk photograph. We print 者.'), (78, 1): ('無。乙本別處多寫「无」；這裡維基文庫、1980年和2014年整理本都作「無」，帛書照片上筆畫繁密，也是「無」。', 'Reading: 無. Copy B mostly writes 无; here Wikisource and the 1980 and 2014 editions all have 無, and on the silk photograph the strokes are dense: it is 無.'), (78, 2): ('莫（「而」後面）。維基文庫和1980年整理本留作缺文；2014年整理本據圖版上的殘筆讀出「莫」。今從2014年整理本。', 'Reading: 莫 (after 而). Wikisource and the 1980 edition treat it as lost; the 2014 edition reads 莫 from the strokes left on the plate. We follow the 2014 edition.'), (78, 3): ('訽。維基文庫作「詬」；1980年和2014年兩種整理本都作「訽」，讀作「詬」。今從兩種整理本。', 'Reading: 訽. Wikisource has 詬; the 1980 and 2014 editions both have 訽, read as 詬. We follow the two editions.'), (79, 3): ('勶。維基文庫作「徹」；1980年和2014年兩種整理本都作「勶」，讀作「徹」。今從兩種整理本。', 'Reading: 勶. Wikisource has 徹; the 1980 and 2014 editions both have 勶, read as 徹. We follow the two editions.'), (79, 4): ('人。維基文庫和1980年整理本留作缺文；2014年整理本據湖南博物館2002年照片上新拼合的一塊殘片讀出「人」。今從2014年整理本。', 'Reading: 人. Wikisource and the 1980 edition treat it as lost; the 2014 edition reads 人 from a scrap newly joined on a photograph the Hunan Museum took in 2002. We follow the 2014 edition.')}
used=set()
for n in (73,74,75,76,77,78,79):
    p=f'/root/w/build/src/laozi-{n}.txt'; L=[l for l in open(p).read().rstrip('\n').split('\n') if not re.match(r'KE?: ',l)]
    out=[];i=0
    def flush():
        if (n,i) in K:
            used.add((n,i)); tail=[]
            while out and not out[-1].strip(): tail.append(out.pop())
            out.extend(('K: '+K[n,i][0],'KE: '+K[n,i][1])); out.extend(tail)
    seen=False
    for l in L:
        if seen and (l.startswith('---') or l.startswith('@p')): flush(); seen=False
        if l.startswith('T:'):
            if seen: flush()
            i+=1; seen=True
        out.append(l)
    if seen: flush()
    open(p,'w').write('\n'.join(out)+'\n')
print(set(K)-used)
