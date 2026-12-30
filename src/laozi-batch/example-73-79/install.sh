R=/home/user/zhuangzi-reader; cd /root/w/tmpsite; cp $R/src/dict/* src/dict/
for n in 67 68 69 70 71 72; do python3 -I src/build.py $R/src/laozi-$n.txt site/chapters/laozi-$n.json $R/src/meta-laozi-$n.json | tail -2; cmp $R/src/laozi-$n.han.txt /root/w/skel/base-$n.han; done
python3 -I src/dict/build_dict.py /root/w/packet/dict-revised.json --worklist /root/w/wl2.txt; grep -v 'NO ENTRY' /root/w/wl2.txt
