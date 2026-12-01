# مولّد صور العرض (Mockups)

1. `pdftoppm -r 280 -png -f 1 -l 1 files/NAME.pdf raw/NAME` ثم `python3 cut.py raw/NAME-1.png cut/NAME` لقصّ بطاقات الأشهر.
2. `pdftoppm -r 150 -jpeg -f 2 -l 2 files/NAME.pdf cut/NAME-p` وأعد تسميتها إلى `cut/NAME-2.jpg` (الورقة المطبوعة على الطاولة).
3. أضف ألوان المشهد للقالب داخل `scene.html` (الكائن P)، ثم `node mock.js <dir> <out>`.
