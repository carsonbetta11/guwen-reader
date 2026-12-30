#!/bin/bash
# fetch.sh "title" outfile
UA="reader-research-bot/1.0 (generic)"
for i in 1 2 3 4; do code=$(curl -s -A "$UA" -o "$2" -w '%{http_code}' --get "https://zh.wikisource.org/w/index.php" --data-urlencode "title=$1" --data-urlencode "action=raw"); [ "$code" = 429 ] && sleep 20 || break; done; echo "$code $(wc -c <"$2") $1"; sleep 1.5
