# PuttClub — Master Rules & Library (صفر تا صد)
### مرجع واحد برای هر اجنت/انسانی که روی تجهیزات PuttClub کار می‌کند
نسخه: 2026-12-27 · وضعیت جاری: LEG45 v7 در حال تکمیل روی مک‌بوک (Blender 5.2.2 / Metal GPU)

> اگر اجنتی جایگزین شد، با همین فایل (بدون هیچ پیش‌فرضی) باید بتواند کار را ادامه دهد.
> توکن‌ها و رمزها **هیچ‌وقت** در این فایل نوشته نمی‌شوند؛ محل vault در بخش ۲ آمده است.

---

## ۱) مأموریت و اصل طلایی
- همه تجهیزات سه‌بعدی PuttClub باید «عضو یک خانواده واحد» باشند: یک روش ساخت، یک متریال، یک رنگ، یک لوگو.
- **Engineering accuracy first. PuttClub identity always. Visual quality throughout.**
- هر دستگاه باید مکانیزم واقعیِ خودش را داشته باشد و دقیقاً کار کند (حرکت واقعی در بلندر، با pivot و محدودیت درست — نه نمایشی).
- دقت و جزئیات فراموش نشود: پیچ تا پیچ، همه قطعات مجزا و نام‌دار.

## ۲) زیرساخت مک‌بوک (MacBook Pro بابک) — نحوه اتصال
سه پل HTTP روی Tailscale Funnel (دامنه `babaks-macbook-pro.tail72e506.ts.net`):
| سرویس | نشانی | کاربرد |
|---|---|---|
| Xcode/Mac shell | `https://…ts.net:8443` | shell، پایتون، ساخت پوشه/فایل، git |
| Blender | `https://…ts.net` (443) | اجرای bpy داخل Blenderِ باز (دید زنده روی صفحه) |
| Unreal | `https://…ts.net:10000` | (فعلاً بدون کاربرد در این پروژه) |

قواعد سخت اتصال:
- توکن هر سرویس فقط در هدر `Authorization: Bearer <TOKEN>`؛ هرگز در URL/لاگ/git چاپ نشود. توکن‌ها در vault مک: `~/Library/Application Support/agent-bridges/*.tokens.json` (خواندن بدون چاپ در خروجی).
- کارهای شل/فایل همیشه از `:8443/shell` یا `:8443/exec`؛ اجرای bpy فقط از `:443/exec`.
- تنظیمات شبکه/Tailscale/Funnel را دست نزن. `sudo` کار نمی‌کند (بدون TTY).
- خروجی هر دستور سقف ۵۱۲KB دارد: خروجی بزرگ را به فایل بنویس و تکه‌تکه بخوان.
- پایتون پیش‌فرض مک 3.9.6 است (match-case و `int | None` کار نمی‌کنند)؛ در صورت نیاز پایتون جدیدتر را با `/exec` و پارامتر `python` صدا بزن.
- `200`=موفق · `401` بی‌توکن=بی‌معنی درباره route · `404` با توکن=route نیست · `502`=نرم‌افزار پایین است نه تونل · `429`=۶۰ ثانیه صبر.
- قبل از هر کار برگشت‌ناپذیر (حذف/overwrite گسترده/انتشار) از کاربر تأیید بگیر.
- کار طراحی باید **زنده روی صفحه مک‌بوک دیده شود**: bpy از داخل Blender GUI باز اجرا می‌شود؛ رندرها بعد از تولید روی مک باز شوند.

سخت‌افزار مک: Apple M4 Pro · 12 هسته CPU · 24GB RAM · GPU شانزده هسته Metal 4 · ~153GB فضای خالی.
Blender: 5.2.2 LTS در `/Applications/Blender.app` — Cycles روی **Metal GPU** (در userpref ذخیره شده؛ بعد از هر ری‌استارت بلندر چک شود: Preferences > System > Cycles Render Devices = Metal فعال).

## ۳) نقشه پوشه‌ها و فایل‌ها
```
~/Desktop/Gym Equipment at PuttClub/
├── PUTT_CLUB_MASTER_LIBRARY_v1.blend      ← کتابخانه اصلی روی مک (Blender 5.2)
├── puttclub-3d-library/                   ← کلون ریپو (سایت + دارایی‌ها)
│   ├── index.html                         ← سایت GitHub Pages
│   ├── data/equipment.json                ← مانیفست تجهیزات (منبع رجیستری)
│   ├── public/models/*.glb  previews/*.png
│   ├── assets/source/*.blend              ← بلندهای ایزوله هر دستگاه + کپی Master
│   └── vendor/three...                    ← Three.js (هویت وندور را کامل ببند!)
├── exports/  renders/  scripts/  docs/    ← این فایل در docs/
```
- ریپو: `https://github.com/babakmoradvand-lab/puttclub-3d-library` — سایت: `https://babakmoradvand-lab.github.io/puttclub-3d-library/`
- آرشیو Drive: پوشه پروژه در Google Drive؛ فایل Master آنجا با آخرین نسخه همگام می‌ماند (به‌روزرسانی با `update_file`).
- کپی ریپویی Master همیشه معادل آخرین checkpoint است (فرمت Blender 4.5 برای سازگاری با سندباکس/ایجنت‌های دیگر).

## ۴) ساختار کتابخانه داخل بلندر (Master)
یک فایل بلندر واحد = همه دستگاه‌ها + یک کتابخانه متریال واحد.
- صحنه: `PuttClub | Master Library` · ردیف دستگاه‌ها روی محور X (هر دستگاه `PC_ROOT__<ID>` در `OX` خودش)
- ریشه: `PC_ASSETS__EQUIPMENT` ← زیرهر دستگاه `PC_ASSET__<ID>` با کالکشن‌های استاندارد:
  `GEOMETRY, HARDWARE, MECHANISM, MOVING_PARTS, CONTROLS, BRANDING, UPHOLSTERY, WEIGHT_SYSTEM, SAFETY`
- استیج مشترک: `LIB__*` (پدها، چرخ‌ها، گریپ‌ها، فستنرهای مرجع) — از همین‌ها reuse می‌شود.
- مسترهای کاننیکال: صفحات `PC-PLATE-0125..2500`، هالترها `PC-BAR-014/015/025` — در همه دستگاه‌ها **اینستنس کالکشن** می‌شوند (`PC_BAR_PLATE__PC-PLATE-2500__L/R` و …)، هرگز از صفر ساخته نمی‌شوند.

## ۵) متریال و رنگ — قانون طلایی (دقیقاً مثل دستگاه‌های قبلی)
۲۰ متریال کاننیکال `PC_MAT__*` — هیچ تقریب جدیدی ساخته نشود:
| متریال | نقش |
|---|---|
| `PC_MAT__FRAME` | **بدنه همه دستگاه‌ها (ذغالی)** — تنها رنگ بدنه مجاز |
| `PC_MAT__LEATHER` | چرم پدها (بافت/زبری کاننیکال) |
| `PC_MAT__GOLD_PIPING` | پایپینگ طلایی دور پدها |
| `PC_MAT__STITCH` | دوخت پدها |
| `PC_MAT__LEATHER_DEBOSS` | حک برجسته لوگو روی چرم |
| `PC_MAT__GOLD_WORDMARK` | متن/لوگوی طلایی (ورد‌مارک) |
| `PC_MAT__GOLD_HARDWARE` | یراق طلایی: کلاهک‌ها، دسته‌ها، کالرها، اینسرت صفحات |
| `PC_MAT__FASTENERS` | پیچ‌ومهره/واشر (مشکی) — همیشه همین |
| `PC_MAT__BAR_CHROME` / `BAR_KNURL` | راد و هالتر کروم / قسمت آج‌دار گریپ |
| `PC_MAT__RUBBER` | لاستیک: کف‌پوش، تایِر، فوت‌پد |
| `PC_MAT__LINING` | آستر زیر پد |
| `PC_MAT__PLATE_<kg>_METAL` | رنگ اختصاصی هر وزن صفحه (سیستم رنگی صفحات) |
- `PC_MAT__FOREST_METAL` سبز بود و فقط روی لگ‌پرس قدیمی استفاده شده بود → **از v7 حذف شد؛ بدنه فقط FRAME**.
- چرم‌ها همیشه از پدهای BENCH واقعی reuse می‌شوند (هندسه+متریال+دوخت+پایپینگ+دِبوس یکجا).

## ۶) لوگو — سبک حک کاننیکال
- وردمارک طلایی: متریال `GOLD_WORDMARK`، اکسترود ظریف **0.0004** (نه بیشتر — 0.0015 قبلاً اشتباه بود).
- سایزهای کاننیکال FONT: وردمارک تیر `0.075` · برند بالای دستگاه `0.043–0.08` · برند پست `0.016` · حروف ریز صفحات `0.012–0.033`.
- جای‌گذاری‌ها: وردمارک روی تیر جلو، پلاکارد بالای آپ‌رایت، برند روی پوسته پشت پشتی، دِبوس روی چرم پشتی/صندلی (حک فیزیکی در هندسه، نه تصویر شناور).
- جهت متن همیشه نسبت به بیننده نهایی چک شود (F/T روبه‌رو/پشت/کنار رندر گرفته شود).

## ۷) قوانین مهندسی ساخت (هر دستگاه)
1. **اول تحقیق**: ابعاد و مکانیزم واقعی کلاس دستگاه از مستندات سازنده/فروشنده پیدا شود (عدد دقیق سازنده > محدوده کلاس > تخمین مستندشده). قسمت نامشخص = «تأییدنشده» برچسب بخورد، هرگز با قطعیت ادعا نشود.
2. **قطعه‌به‌قطعه**: هر قطعه آبجکت نام‌دار جدا با کالکشن استاندارد (فریم، پیچ سه‌تکه، محور/بلبرینگ، ریل/کشویی، پد/صندلی، اهرم، قفل/ایمنی…). مش واحد ممنوع.
3. **Reuse قبل از ساخت**: صفحه/هالتر/پد/چرخ/گریپ/فستنر از مسترهای کتابخانه (اینستنس یا کپی shared-data با transform درست).
4. **حرکت واقعی**: مکانیزم متحرک با pivot دقیق روی محور واقعی (مثل اسلد روی محور ریل ۴۵°)، والد درست، و **انیمیشن واقعی در خود بلندر** (keyframe) — اندازه‌گیری عددی در اسکریپت اثبات شود (مثلاً کورس اسلد دقیقاً 0.500m).
5. **Game-ready**: سلسله‌مراتب درست، قطعات متحرک جدا، نقاط `CHAR_HIP/FOOT_L/R/HAND_L/R`، پراپ‌های روت (زاویه، کورس، ضریب نیرو، بار شروع، حداکثر بار، وضعیت بارگذاری)، وضعیت بدون بار یا با بار طبق نیاز دستگاه — صریح در پراپ‌ها.
6. **واحد متریک**؛ جهت سطوح کاربر همیشه نسبت به صندلی/کاربر چک شود؛ هیچ قطعه‌ای زیر کف (z≥0) نرود.
7. اسکریپت‌های ساخت پارامتریک (Blender Python API) در `tools/` هر محیط نگه داشته شوند تا بازتولیدپذیر باشد.

## ۸) رجیستری دستگاه‌ها (خودکار از equipment.json)
| id | نام انگلیسی | وضعیت | ابعاد |
|---|---|---|---|
| leg-press-45 | PuttClub Leg Press 45° (PC-LEG45-001) | ساخته‌شده — v7: بدنه FRAME کاننیکال + صفحات استاندارد سوار | 2.60 × 1.70 × 1.61 m |
| press-incline-2x25kg | PuttClub Incline Press — Final 2×25kg | نسخه نهایی مجاز |  |
| press-flat | PuttClub Flat Press | ساخته‌شده |  |
| press-seated-flat | Seated Chest Press — Flat | ساخته‌شده |  |
| press-seated-incline | Seated Chest Press — Incline | ساخته‌شده |  |
| press-seated-decline | Seated Chest Press — Decline | ساخته‌شده |  |
| press-lying-flat | Lying Chest Press — Flat | ساخته‌شده |  |
| press-lying-incline | Lying Chest Press — Incline | ساخته‌شده |  |
| press-decline-power-smith | Decline Power Smith Dual | ساخته‌شده |  |
| smith-001-with-bench | Smith PC-SMITH-001 + Bench PC-BENCH-001 | ساخته‌شده |  |
| barbells-collection | PuttClub Barbells Collection | ساخته‌شده |  |
| plates-collection | PuttClub Weight Plates Collection | ساخته‌شده |  |

## ۹) دستگاه LEG45 پارس (PC-LEG45-001) — جزئیات جاری v7
- رفرنس عکس کاربر `IMG_0566.webp` + ابعاد کلاس تجاری (Signature/PL7318/GC-5081): طول ~2.35–2.49m، فوت‌پلیت ~0.70×0.45 تا 0.77×0.59.
- ساخته‌شده: ریل ۴۵° دوقلو کروم (1.75m) + هوزینگ خطی **همراه اسلد**؛ اسلد با keyframe واقعی فریم 1–90 و کورس 0.50m (rest: فوت‌پلیت بالا-ریل، HIP→FP = 0.72m)؛ فوت‌پلیت آج‌دار 0.80×0.55 رو به صندلی + گراب‌بار؛ صندلی و پشتی = کپی واقعی پدهای BENCH (transform محور-به-محور bench→leg + چرخش +12° برای خواب پشتی)؛ چرخ‌های حمل BENCH؛ هورن لود خالی 0.36m با **صفحات کاننیکال 2500 اینستنس‌شده (۴ عدد هر سمت، نام نود `PC_PLATE_LOAD_L/R1-4`)**؛ استوریج با **صفحات 2000 (`PC_PLATE_STORE_*`)**؛ پلاکارد طلایی؛ بدنه FRAME کاننیکال (از v7).
- نودهای تعاملی سایت: اسلد = نود شامل `SLED_PIVOT` (حرکت روی DIR سه‌بعدی `[0.7071,0.7071,0]` × کورس 0.5)؛ پشتی = `PC_BACKREST_PIVOT` (چرخش محور محلی Z، بازه ‎−14°…+14°)؛ صفحات با visibility نودهای بالا.
- پراپ‌های روت: `sled_angle_deg=45, rail_length_m=1.75, usable_stroke_m=0.50, force_per_kg_N=3.1, tare_kg=35, max_plate_kg=200, loaded_plates=…` (مقادیر زنده در فایل).
- اختلاف‌های صادقانه با عکس مرجع: ریل رادکروم به‌جای باکس (تفسیر پریمیوم)، آپ‌رایت بلندتر، صندلی فریم‌باز BENCH به‌جای پوسته بسته.

## ۱۰) پایپ‌لاین خروجی (بلند ایزوله + GLB + پیش‌نمایش)
1. از Master: فقط کالکشن دستگاه + استودیو + مسترهای صفحات نگه داشته شود؛ بقیه حذف (در کپی کاری، نه در فایل اصلی!).
2. **اینستنس‌ها را در خروجی realize کن**: اینستنس کالکشن با `use_selection` نود خالی صادر می‌شود — کپی‌های shared-data زیر همان نود ساخته شوند (در Master اینستنس کاننیکال دست نخورده بماند).
3. GLB: `gltf-transform meshopt` (حفظ نودها و نام‌ها!) — **gltfpack استفاده نشود** (نودها را merge می‌کند و کنترل تعاملی صفحات/مکانیزم از بین می‌رود).
4. چک خروجی: نام نودهای حیاتی در JSON گلوب گِرِپ شود (`SLED_PIVOT`, `PC_PLATE_LOAD`, `PC_BACKREST_PIVOT`, …)؛ حجم منطقی (~3–7MB).
5. پیش‌نمایش: رندر Cycles از نمای عکس مرجع (hero) + کنار/جلو/عقب/سه‌ربع/اکستنشن اسلد برای QA.

## ۱۱) پایپ‌لاین سایت
- استاتیک GitHub Pages؛ فقط تجهیزات **ساخته‌شده** مدل تعاملی دارند (هرگز مدل ساختگی برای تجهیز ساخته‌نشده).
- وندور Three.js کامل commit شود (بستن import closure؛ وگرنه 404 و لود نشدن).
- `equipment.json` همان اسکیما + فیلد اختیاری `articulation` برای کنترل‌های زنده (اسلد/پشتی/وزنه).
- بعد از push: راستی‌آزمایی زنده (raw URLها 200، نسخه قبلی 404، Pages json نسخه جدید).

## ۱۲) کنترل کیفیت سه‌مرحله‌ای (اجباری، هرگز PASS بدون تست)
1. **Visual Accuracy**: رندر چند نما و مقایسه مستقیم با عکس مرجع/دیتاشیت.
2. **Mechanical Accuracy**: حرکت واقعی در بلندر + اندازه‌گیری عددی (کورس، فاصله‌ها، عدم تداخل، z≥0).
3. **Asset/Game Functionality**: GLB لود در سایت، نودهای متحرک/صفحات درست، نقاط CHAR و پراپ‌ها.
گزارش QA در `equipment.json` (`qa`) و این فایل ثبت شود؛ ویژگی تست‌نشده = FAIL/«تست‌نشده».

## ۱۳) نسخه‌بندی و آرشیو
- هر دستگاه نسخه‌دار (`_vN`)؛ با نسخه جدید، فایل قبلی از ریپو و Drive حذف شود (فقط آخرین نسخه زنده).
- Master همیشه در هر سه جا همگام: فایل مک، کپی ریپویی (`assets/source`)، Drive.
- کمیت‌های checkpoint قبل از تغییر زیرساخت/مهاجرت محیط، اجباری است.
- بلندهای اصلی اولیه در Drive آرشیو و با SHA256 تأیید شده‌اند (مرجع تاریخی؛ دست نزن).

## ۱۴) لیست «دست نزن» (Breakage list)
- مسترهای PC-PLATE/PC-BAR و پدهای BENCH و ۲۰ متریال PC_MAT را حذف/تغییر نده (همه دستگاه‌ها به آن‌ها وابسته‌اند).
- purge در فایل ادغام‌شده می‌تواند Node Group/تکسچر کاننیکال را بزند — با احتیاط.
- توکن‌ها را در هیچ فایل/لاگ/git نگذار؛ کانفیگ Tailscale/Funnel را تغییر نده.
- جهت سطوح کاربر (فوت‌پلیت/پشتی) را با رندر چک کن — اشتباه جهت، اشتباه کلاسیک است.
- در سندباکس قدیمی (رم ۲GB) رندر صحنه کامل OOM می‌دهد؛ کار سنگین از این به بعد روی مک (GPU) است.

## ۱۵) تاریخچه تغییرات (خلاصه)
- v1–v3 لگ‌پرس: رد شدند (ساختار/شباهت). v4: اولین نسخه Masterمحور + انتشار سایت.
- v5: بازسازی مهندسی طبق پرامپت صنعتی کاربر (تحقیق ابعاد، قطعه‌به‌قطعه، اسلد متحرک واقعی).
- v6: اصلاح reuse — پدها و چرخ‌های واقعی BENCH، رفع باگ هوزینگ ثابت، کلاهک‌ها.
- v7: یکسان‌سازی کامل هویت با دستگاه‌های قبلی — بدنه FRAME، لوگوی کاننیکال، صفحات استاندارد سوار، BACKREST_PIVOT.
- مهاجرت زیرساخت به مک‌بوک پرو (Blender 5.2 + Metal GPU) + این سند.


---

## 2026-12-27 — Mac session update (CRITICAL fixes)

### Bug 1: leg plate hosts never instanced (instance_type)
The v7 sandbox fix created plate host empties via data API setting only
`instance_collection`. Without `instance_type='COLLECTION'` the depsgraph
never generates instances — leg plates were silently missing in viewport,
renders and DG everywhere (MC/Smith hosts were created properly and worked).
Fix on Mac: replaced all 12 leg hosts with copies of working MC hosts.

### Bug 2: Object.copy() plate meshes are dropped by Cycles
`obj.copy()` of plate MESH objects produces objects that Cycles silently
does not render (instances too). Fonts/curves unaffected; originals fine.
Fresh objects (`bpy.data.objects.new(name, shared_data)`) render correctly.
RULE: never realize/copy plate meshes with `.copy()` for Cycles-visible
results — use fresh objects + shared mesh data + copied modifiers.

### Decision: leg plates realized in Mac Master
All 12 leg hosts (LOAD_L1-L4/R1-R4 = 4x25kg/side, STORE_LT/LB/RT/RB = 20kg)
realized permanently: fresh objects (shared canonical mesh data, modifiers
copied) parented under the host empties; hosts now `instance_type='NONE'`,
`instance_collection=None`, names unchanged (`PC_PLATE_LOAD_L1` etc.) so
site GLB toggles keep working. Verified: hero/side/side-extended Cycles
renders — sled + plates travel together on the 45-degree rails.
MC/Smith/press plates remain instances: their Mac Cycles renders show
fonts only (known issue); site GLBs are unaffected (export realizes them).

### File state (source of truth moved to Mac)
- CURRENT: `~/Desktop/Gym Equipment at PuttClub/PUTT_CLUB_MASTER_LIBRARY_v1.blend`
  on Babak's MacBook (Blender 5.2, saved 2026-12-27).
- Backup before realize: `PUTT_CLUB_MASTER_LIBRARY_v1_pre_realize_backup.blend`
  (same folder). Repo/sandbox copies = checkpoint `4bfe426` (pre-fix).
- Do NOT open the 5.2-saved Master in sandbox Blender 4.5 (downgrade risk).
  Future GLB exports: Mac Blender 5.2 CLI headless.
- Eevee render through the bridge crashed the GUI once (2026-12-27);
  Blender relaunched cleanly from saved file. Use Cycles/Metal via bridge.

### Pending (next)
- Site viewer controls in `index.html`: plate-weight visibility
  (`PC_PLATE_LOAD_*` / `PC_PLATE_STORE_*` nodes), sled travel
  (`SLED_PIVOT`), backrest angle (`PC_BACKREST_PIVOT`). GLB nodes exist.
- Minor cosmetic: pivot fastener heads `.002/.004` (near base bar,
  y=-0.85, z=0.19) can look slightly detached in side view — verify seating.
- Sync realized Mac Master to Drive when convenient.


---
## 2026-12-27 — v9 structural corrections (per IMG_0566) + TEST BENCH on Mac

### What changed on the Mac Master (Blender 5.2, saved)
- **Top placard REMOVED**: `placard plate`, `placard post ±1`, `placard text` deleted.
  The gold wordmark now sits directly on the rear top crossbar profile (front face,
  same style/extrude as the lower front logo). No separate plate anywhere.
- **Rear column gap closed**: added `rear column connector L/R` boxes bridging the
  inclined column top and the rear uprights (the ~0.20 m gap at the top is gone).
- **SECOND loading horn per side (user confirmed `sled2`)**: the lower loading horn
  set (base plate + horn + collar) was copied with delta (+0.65, 0, +0.60) along the
  sled travel direction and parented to `SLED_PIVOT` (originals were already sled
  children). New plate hosts `PC_PLATE_LOAD_UL1/UL2` and `UR1/UR2` (2x 25 kg per side)
  realized with the work28/29 method (fresh objects + shared canonical data +
  copied modifiers). **Each side now has exactly 2 loading-horn plate zones** like the
  reference photo: lower (static offset on sled) + upper (on the sled itself).
  VERIFIED frame 90: both horn sets + plates travel together up the 45deg rail.
- **Storage doubled**: second 20 kg plate on every storage horn
  (`PC_PLATE_STORE_LT2/LB2/RT2/RB2`). Floor stack added: `PC_PLATE_FLOOR_2500/2000/1500`
  lying flat behind the machine.
- **Backrest angle corrected**: `PC_BACKREST_PIVOT` rotated +10deg about world Y at the
  pivot (pad plane ~57deg -> ~47deg from horizontal, matching the reference).
  The seat is NOT a pivot child, so the seat stayed level (verified: all 24 pivot
  children are `BACK | ...` parts only).
- **Floating fasteners cleaned**: `PIVOT | main fastener` parts whose bbox was >0.04 m
  from every other leg-45 mesh were deleted (auto bbox-distance rule); the rest were
  shifted onto the frame side surface (y=+-0.455). Saved to Master.

### Key mechanical fact (re-confirmed by probe)
- **Sled motion = TRANSLATION, not rotation**: `SLED_PIVOT` location keyframes move it
  (+0.353, 0, +0.353) = 0.500 m along the 45deg rail, frame 1 -> 90. Any web-side sled
  control must translate the node along (0.707, 0.707, 0) in glTF space, NOT rotate it.
- Backrest pivot local rotation (Blender Euler XYZ): (-1.571, 0.175, 0) after the +10deg fix.

### GLB export (now on the Mac, Blender 5.2 — do NOT export from sandbox 4.5)
- Script pattern (work33/34): fastener cleanup + save; zero root location IN MEMORY only
  (root is already at origin; the +43.6 Mac offset lives in collection instance_offset,
  not in object locals — exported GLB sits near origin, which is correct for web);
  FONT/CURVE -> evaluated mesh in memory; cap SUBSURF to 1 in memory;
  `export_scene.gltf(use_selection, export_apply, no animations, meshopt EXT)`.
- Raw meshopt GLB was 26.5 MB; then on Mac:
  `npx @gltf-transform/cli@4.5.1 quantize` + `meshopt` -> **6.6 MB, 936 nodes**,
  node names preserved (`SLED_PIVOT`, `PC_BACKREST_PIVOT`, all `PC_PLATE_*` hosts).
- (Mac npm gotcha: default ~/.npm cache is root-owned -> use `npm_config_cache=/tmp/pc-npm-cache`.)

### TEST BENCH (new, user request)
- `test/index.html` in the repo: local functional test page, three.js viewer (same vendor
  + MeshoptDecoder as the main site), device list from `data/equipment.json`, and
  **auto-detected functional controls** per model:
  plate steppers from `PC_PLATE_LOAD_*` / `PC_PLATE_STORE_*` / `PC_PLATE_FLOOR_*` node
  names (visibility count), sled slider translating `SLED_PIVOT` 0..0.50 m along the
  45deg rail, backrest slider rotating `PC_BACKREST_PIVOT` +-25deg about the hinge.
  **Rule: every new device must be exported with this naming convention so it appears
  fully testable in TEST BENCH automatically.**
- Run on the Mac: `cd puttclub-3d-library && python3 -m http.server 8811`
  then open `http://127.0.0.1:8811/test/` (started 2026-12-27, nohup, log /tmp/pc-test-server.log).
- Git push from the Mac works (credentials in keychain; `git ls-remote` verified) —
  Mac can commit/push directly; sandbox then `git pull --ff-only`.

### Files
- Mac Master: `~/Desktop/Gym Equipment at PuttClub/PUTT_CLUB_MASTER_LIBRARY_v1.blend` (v9, saved)
- Renders: `renders/leg45_v9_hero.png`, `leg45_v9_upper.png`, `leg45_v9_side_ext.png`
- GLB: `public/models/leg-press-45.glb` (6.6 MB meshopt+quantized), preview `public/previews/leg-press-45.png`


---
## 2026-12-27 — v10 corrections (user photo review): horn mount, gussets, backrest, root-offset gotcha

User reviewed Blender viewport photos and flagged: (1) new upper loading horn floats
unconnected, (2) parts overlap each other, (3) backrest angle wrong, (4) the two
under-sled triangles are wrong. Diag (work35/35b) measured in local root space:
- Upper horn base plate was 45 mm from the sled rod-housing outer face and offset
  ~107 mm perpendicular from the housing band — touching nothing (lower horn is
  welded to `sled cheek`, the copied upper horn was not).
- Collision scan at frame 90: upper loading plates overlapped storage 20 kg plates
  (32 bbox pairs). Frame-1 upper plate XZ center dist to storage top plate = 0.357 m
  (< 0.45 m needed).
- Old gussets were big rectangular slabs; their vertical edge only touched the
  diagonal column face at one point and reached into the sled sweep zone.
- Backrest pad measured 47.5deg from horizontal (PCA on evaluated verts).

Fixes (work36, saved):
- Upper horn assembly (6 horn copies + UL/UR hosts) shifted -0.38 m along the sled
  rail direction (-0.2687,-0.2687): frame-90 clearance to storage plates now
  0.481 m center distance = 31 mm clear; still clear of lower plates (XZ 0.504 m).
- New mount per side, parented to SLED_PIVOT, PC_MAT__FRAME: `upper horn cheek`
  rotated plate (0.50 along rail x 0.36 perp, y center +-0.439 thickness 0.047,
  embeds housing outer face 0.415 and horn base plate) + `upper horn shelf`
  under the base plate. Horn now visually/mechanically welded housing<->base plate.
- Gussets replaced: triangular prisms (bmesh recalc normals) at each column foot,
  front and rear, both sides, y center +-0.422 (outside column face, clear of sled
  cheek sweep y>=0.452 and housing y<=0.415). Front: (-0.30,top),(-0.62,0.08),
  (-0.86,0.08); Rear: (-0.24,top),(-0.10,0.08),(0.16,0.08) in (x,z) local;
  top_z auto-limited by sled cheek clearance (0.26). Edges embed into column band
  and base rail (rail top z=0.17) -> real load path column -> gusset -> base rail.
- Backrest: additional +7.5deg about world Y at PC_BACKREST_PIVOT ->
  measured **40.0deg from horizontal** (matches reference ~40-45deg).

### CRITICAL GOTCHA — root offset (caused one broken save)
- The Mac machine offset is **`PC_ROOT__PC-LEG45-001.location = (43.733, 0, 0)`**,
  NOT collection instance_offset (that is 0). Object locals are near origin;
  root carries the +43.733 slot offset. Floor-plate hosts are loose (parent None)
  at world x~45.05 and must NOT be shifted.
- Export scripts zero root.location IN MEMORY ONLY. The Mac Blender GUI session is
  PERSISTENT: work33 zeroed it, never reloaded, and work36's save then persisted
  root=(0,0,0) -> machine vanished from renders (instances at origin). Fixed in
  work39 by restoring (43.733,0,0) + save.
- **RULE: every export script must `bpy.ops.wm.open_mainfile(MASTER)` after export
  to reload clean state (work40 does this). Never save from a session where root
  was zeroed for export.**

### Export v10
- GLB re-exported on Mac (Blender 5.2 meshopt) + gltf-transform quantize/meshopt:
  6.9 MB, 940 nodes (`upper horn cheek/shelf`, new gussets present). Preview updated
  to leg45_v10_hero.png. Renders: renders/leg45_v10_{hero,upper,side90,back,gusset}.png

- v11 (same day): backrest pad set to exactly **45.0deg** from horizontal (user spec;
  PCA-verified 40.0 -> 45.0, work41). GLB re-exported accordingly (6.9 MB).
- TEST BENCH launcher for the Mac: `~/Desktop/Gym Equipment at PuttClub/تست دستگاه‌ها.command`
  (double-click: starts local server on :8811 if needed, opens http://127.0.0.1:8811/test/).
  User wants a file in the Desktop project folder to open directly — keep this .command
  updated; the in-repo page remains test/index.html.

## 2026-12-27 — v12: TEST BENCH black viewport fixed + GLB material patch (CRITICAL)

User report (Safari, image-7): TEST BENCH page loaded, controls visible, viewport black,
no machine. Root causes found via headless-Chrome screenshots on the Mac + debug footer:

1. **Stray loose objects blew up the GLB bounding box (47.16 m).** Five leg-press objects
   had `parent=None` with world-space locations (already-baked root offset 43.733):
   `rear column connector L/R` (44.555,±0.39,1.36) and the three floor-plate hosts
   `PC_PLATE_FLOOR_2500/2000/1500` (45.05,-0.395,...). glTF export emitted them at local
   coords ~45 m from the machine → TEST framing used a ~47 m bbox → machine invisible
   (also 4 stray `BACK | upholstery captive screw.019/.021/.022/.023` sat below ground
   z=-0.28; deleted). FIX in Master (work42/work44, saved): parent all 5 under
   `PC_ROOT__PC-LEG45-001` preserving world matrices; deleted the 4 screws. GLB bbox now
   3.43×1.50×1.92 m. RULE: every PC-LEG45-001 object must be under the root (or a pivot/host
   under it) — hosts created loose at world coords silently corrupt web framing.
2. **Procedural materials export WHITE in glTF.** `PC_MAT__FRAME` base = MixRGB(MULTIPLY)
   of palette "Frame graphite" × noise MapRange (0.96–1.04); roughness = MapRange
   (0.405–0.465). Blender's glTF exporter cannot bake MixRGB/MapRange/Noise chains →
   emits NO baseColorFactor (white) and NO roughnessFactor (1.0). `PC_MAT__LEATHER[_DEBOSS]`
   base = dye-group mix × MapRange gray; exporter instead baked the pebble relief image as
   baseColorTexture (mid-gray pads). Plate metals lost roughness the same way.
   FIX: post-export patch of GLB material JSON — `tools/patch_leg_glb.py` (repo) sets
   FRAME base [0.0212,0.0252,0.0262] rough 0.44; LEATHER/DEBOSS flat dark-green
   [0.0055,0.031,0.017] rough 0.40 (textures stripped); plate metals rough 0.35; LINING 0.68.
   Palette values live in node group `PC_PALETTE_MASTER` (RGB nodes). Other machines' GLBs
   already carry base colors — only leg-press (Mac exports) was affected.
   PIPELINE RULE: after quantize+meshopt on the Mac, ALWAYS run patch_leg_glb.py on the
   exported GLB before serving/publishing. (Longer-term: rebuild FRAME/LEATHER nodes with
   direct Principled defaults for native export — not done; Blender look preserved.)
3. TEST BENCH page hardening (`test/index.html`): lighting = RoomEnvironment only (identical
   to site viewer; extra directional/ambient lights blew out metals); robust bbox fallback;
   model re-centered; delayed re-frame; debug footer (bbox/center/cam/tris). Verified with
   headless Chrome on Mac (SwiftShader): machine renders framed, dark frame/green leather.
4. GLB v12: 6,881,360 B, SHA256 40698bea79961688fe61a38e6f9baccfdac84b51d08f186349e266da408e76d0,
   936 GLB nodes (940 minus the 4 deleted stray screws; pivots/hosts contract unchanged).

## 2026-12-27 — v13: user photo QA round (feet detached / backrest reversed / rails protruding)

User photos from TEST BENCH (image-8/9/10) reported three defects; all verified numerically
on the Mac and fixed in Master (work45, saved), GLB re-exported + patched (6,871,540 B,
SHA256 3297f9c0ee456e8290b66616a99036ffb27d4157591ee7e157d6856831235ef0):

1. **Rubber feet detached (20 mm gap).** Feet pads z 0.000–0.040 sat below base rails
   (bottom z=0.060) — visible floating pads under the rails. FIX: stretched the 6 pads in Z
   (×1.5 about z=0) → z 0.000–0.060, touching rail bottoms and ground. NOTE: earlier PCA
   "45.0° verified" checks only measured the pad plane's unsigned angle — lean DIRECTION
   was never verified (see 2).
2. **Backrest installed reversed.** The pad leaned FORWARD toward the footplate (signed
   axis ≈ (+0.707,0,+0.707) from hinge), so the TEST angle slider also acted reversed.
   FIX: rotated `PC_BACKREST_PIVOT` by −90° about world Y at the hinge (work45; same
   matrix pattern as work41). Signed pad axis now (−0.705,−0.062,0.706) = leaning BACK
   away from footplate, 44.9° from horizontal; leather/deboss face toward footplate
   (verified in Cycles seat closeup). TEST slider sign verified with new deep-link params
   (`?back=20` → 65° more upright; `?back=-20` → 25° flatter). RULE: after any pivot work,
   verify SIGNED axis direction (toward/away from footplate), not just unsigned PCA angle.
3. **Sled rod housings protruded 0.56 m at end of stroke.** `rod housing L/R` are simple
   8-vert box beams parented to SLED_PIVOT spanning rail-axis t [0.06, 1.83] at rest
   (t measured from rod bottom end along 45° axis; rods t [0, 1.772], static inclined
   beams t [−0.06, 1.83]). At frame 90 they reached t=2.33 — sticking out past the rear
   crossbar (user photo-10). FIX: clamped housing top verts to t=1.22 (just above the
   upper-horn base plate t≤1.14, so no attachments lost) → f90 top t=1.73 < rod end 1.772.
   Static beams/rods unchanged (their ends meet the rear connectors; rod tips end before
   beam ends). RULE: any sled-parented part's frame-90 t-max must stay ≤ 1.772 (rod end);
   bbox-corner t-projection overestimates rotated parts (cheeks/plates) — judge those by
   world bbox vs uprights.
4. TEST page: added `?sled=` / `?back=` deep-link params (also handy for the user).
   Renders: renders/leg45_v13_{side_f1,side_f90,seat}.png on the Mac.

## 2026-12-27 — v14: backrest face corrected (logo toward footplate) + stray screws + sandbox cleanup

User photo (image-11) after v13: pad leaned back correctly but its BACK faced the footplate
(straps visible, logo away) — "سمتی که لوگو داره باید اینطرف باشه". Root cause: the original
BENCH-pad reuse was MIRRORED (pad axis × logo-normal handedness opposite to correct install),
so v13's −90° Y rotation fixed lean direction but left the face flipped. FIX (work46, saved):
rotated all 16 PC_BACKREST_PIVOT descendants 180° about the pad long axis (measured signed
axis (−0.705,−0.062,0.706)) through the hinge — lean/angle unchanged (44.9°), logo face now
toward footplate (Cycles seatfront render leg45_v14_seatfront.png: PUTT CLUB deboss readable).
Also deleted 4 stray floating captive screws (.018/.020 at (43.13,±0.40,1.22), .024, .025 —
up to 0.94 m off the pad axis; same family as the v12 below-ground strays). GLB 6,884,516 B,
SHA256 bab14f068bb76731b8ad6158957b08929e2799df6721378cc7e2353dfd3d30f2, 985 nodes.
RULE: verify BOTH signed lean direction AND logo-face direction after any pivot work;
deboss-centroid test is useless (deboss material covers most of pad mesh) — use a render
from the footplate side.
Sandbox workspace cleaned per user request (2.6 GB → 0.70 GB): removed sandbox Blender 4.5
(1.1 GB) + tarball, .npm cache, root tools/, google_drive/ downloaded blends, old sandbox
Master .blend copies, duplicate GLBs and 101 fetched screenshot/render JPGs in workspace
root. Standing rule now: ALL Blender work on the Mac (Master 5.2 is source of truth);
sandbox keeps only the git repo, uploads, and bridge scripts (mac_bridge.py, mac_*.py).
