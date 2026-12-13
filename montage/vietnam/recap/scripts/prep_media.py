import json, subprocess, os, sys
sys.path.insert(0, 'scripts'); from shots import SHOTS, END_BG, END
from PIL import Image, ImageOps, ImageFilter, ImageEnhance
C = json.load(open('../work/chrono.json'))
os.makedirs('media', exist_ok=True)
out = {}
for i, d, _, opt in SHOTS + [(END_BG, END, None, {'fit': True})]:
    n = C[i]['f']; src = '../rushes/' + n; stem = f'{i:04d}'
    if n.endswith('.mp4'):
        f = f'media/{stem}.mp4'
        dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
        need = max(d, 2.2, opt.get('sec', 0) + 0.2) + 0.6   # couvre les deux musiques
        st = opt.get('ss', max(0, dur / 2 - need / 2))
        land = C[i]['w'] > C[i]['h']
        if land:  # fond flouté + image entière
            fc = (f"[0:v]{'crop=' + opt['crop'] + ',' if 'crop' in opt else ''}split[a][b];"
                  "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3[bg];"
                  "[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,eq=contrast=1.05:saturation=1.12,fps=30,format=yuv420p")
            args = ['-filter_complex', fc]
        else:
            vf = (f"crop={opt['crop']}," if 'crop' in opt else '') + 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=contrast=1.05:saturation=1.12,fps=30,format=yuv420p'
            args = ['-vf', vf]
        have = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f])) if os.path.exists(f) else 0
        if have < need - 0.05:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{st:.2f}', '-i', src, '-t', f'{need:.2f}', '-an', *args,
                            '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', f], check=True)
        if opt.get('son'):  # son d'origine, même découpe que l'image
            a = f'media/{stem}-son.wav'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{st:.2f}', '-i', src, '-t', f'{need:.2f}', '-vn', '-ac', '2', '-ar', '48000', a], check=True)
        out[str(i)] = dict(file=f, kind='video', son=f'media/{stem}-son.wav' if opt.get('son') else None)
    else:
        f = f'media/{stem}.jpg'
        im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
        land = im.width > im.height
        if opt.get('fit'):  # photo de groupe : image entière, fond flouté, rien de coupé
            f = f'media/{stem}-fit.jpg'; key = f'{i}f'
            bg = ImageOps.fit(im, (1080, 1920), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
            bg = ImageEnhance.Brightness(bg).enhance(0.55)
            w = 1000; h = round(im.height * w / im.width)
            if h > 1340: h = 1340; w = round(im.width * h / im.height)
            fg = im.resize((w, h), Image.LANCZOS)
            y = 120 if h > 1100 else (1920 - h) // 2 - 60   # au-dessus de l'étiquette de lieu
            bg.paste(fg, ((1080 - w) // 2, y)); bg.save(f, quality=90)
            out[key] = dict(file=f, kind='photo', land=False, fit=True); continue
        if not os.path.exists(f):
            h = 2000 if land else int(2200 * max(1, (im.height / im.width) / (1920 / 1080)))
            im.resize((round(im.width * h / im.height), h), Image.LANCZOS).save(f, quality=88)
        out[str(i)] = dict(file=f, kind='photo', land=land)
json.dump(out, open('media/index.json', 'w'), indent=1)
print(len(out), 'médias')
