#!/bin/sh
# Prépare les deux musiques (fichiers sources dans ../work/music, jamais commités).
M=../work/music
# A : début du morceau jusqu'au temps 128, puis la fin (temps 192 → fin), fondu enchaîné 0,4 s
ffmpeg -v error -y -i $M/somewhere-in-vietnam_main-full.wav -i $M/somewhere-in-vietnam_main-full.wav -filter_complex \
  "[0]atrim=0:91.62,asetpts=N/SR/TB[a];[1]atrim=136.95,asetpts=N/SR/TB[b];[a][b]acrossfade=d=0.4:c1=tri:c2=tri" -ar 48000 assets/musique.wav
# B : début du morceau, coupé à la durée de la vidéo (le fondu est fait dans la composition)
ffmpeg -v error -y -i $M/lullaby-full.wav -t 92 -ar 48000 assets/musique-B.wav
