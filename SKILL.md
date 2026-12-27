---
name: persian-pronunciation
description: بررسی و آماده‌سازی تلفظ متن فارسی پیش از تولید صدا یا آهنگ (Persian TTS / lyrics pronunciation check for Suno, ElevenLabs and similar). Use whenever the user has Persian lyrics, poems, narration or a script that will be sung or read by an AI voice, asks about اعراب‌گذاری, کسرهٔ اضافه, آوانویسی or words a voice model mispronounces, or reports a wrong pronunciation to remember, even if they do not mention a skill.
---
# بررسی تلفظ فارسی

متن را طوری آماده کن که مدل صدا درست بخواند، بدون اینکه واژه‌های شاعر عوض شوند. تأیید نهایی با انسان است.

مسیرها نسبت به پوشهٔ همین Skill هستند. فایل‌های خروجی را در پوشهٔ کاری بنویس.

## مراحل
1. `references/rules.md` را بخوان.
2. متن را خط‌به‌خط در `lines.txt` بنویس و اجرا کن:
   `python scripts/pron.py check lines.txt`
   موارد واژه‌نامه و هم‌نگاشت‌ها را گزارش می‌کند. خروجی خالی به معنی درست بودن خط نیست.
3. برای **همهٔ** خط‌ها `review.json` بساز:
```json
{"engine":"suno","lines":[{"n":1,"original":"گل سرخ باغ","roman":"gol-e sorkh-e bāgh","model":"گلِ سرخِ باغ","flag":false,"note":"","respelled":false}]}
```
   - `original`: عین متن کاربر.
   - `roman`: تلفظ مقصود؛ اضافه با `-e` یا `-ye`.
   - `model`: متنی که به مدل صدا داده می‌شود؛ اعراب فقط در جای لازم.
   - `flag`: اگر خوانش قطعی نیست `true` و در `note` گزینه‌ها را بنویس. حدس پنهان نزن.
   - `respelled`: فقط اگر املای واژه را برای تلفظ عوض کرده‌ای `true`، با توضیح در `note`.
4. `python scripts/pron.py validate review.json` و همهٔ خطاها را رفع کن.
5. `python scripts/pron.py page review.json review.html` و صفحه را به کاربر بده. متن نهایی فقط وقتی همهٔ خط‌ها تأیید شوند قابل کپی است.
6. اگر اجرای کد ممکن نیست، جدول (خط، آوانویسی، متن مدل، وضعیت) بده و تأیید صریح بخواه.

## یادگیری از غلط‌ها
وقتی کاربر غلطی گزارش کرد:
`python scripts/pron.py add --word یل --roman yal --model یَل --wrong yel --note "پهلوان"`
برای هم‌نگاشت (مثل مهر) `--type ambiguous` بده و در `--note` همهٔ خوانش‌ها و ترجیح کاربر را بنویس؛ آن را `fixed` نکن.

سپس `references/lexicon.csv` به‌روزشده را به کاربر بده و بگو باید Skill را دوباره آپلود کند؛ تغییر خودبه‌خود ماندگار نمی‌شود.

## محدودیت
این Skill متن ورودی را بررسی می‌کند، نه صدا را. کاربر باید خروجی صوتی را بشنود و غلط‌ها را برگرداند.
