# PuttClub 3D Equipment Library

> **کتابخانهٔ قابل‌انتقال تجهیزات PuttClub** — هر دستگاه ساخته‌شده: مدل سه‌بعدی (GLB بهینه‌شده + سورس Blender قابل‌ویرایش)، تصویر پیش‌نمایش واقعی، مشخصات مهندسی و لینک دانلود مستقیم.
> یک سیستم واحد ساخت، دیزاین، متریال و لوگو در همهٔ دستگاه‌ها؛ انگار یک کمپانی واحد (PuttClub) همه را ساخته است.

🌐 **نمایشگاه تعاملی:** https://babakmoradvand-lab.github.io/puttclub-3d-library/

---

## برای ایجنت‌ها و اپ‌ها — از اینجا شروع کنید

فقط **یک فایل** لازم است: مانیفست کامل کتابخانه.

```
https://raw.githubusercontent.com/babakmoradvand-lab/puttclub-3d-library/main/data/equipment.json
```

هر ورودی (`equipment[]`) شامل `id`، نام فارسی/انگلیسی، توضیح، مشخصات فنی، ابعاد اندازه‌گیری‌شده از مدل، قطعات، متریال‌ها، وضعیت QA و سه لینک دانلود مستقیم است:

| فیلد | کاربرد |
|---|---|
| `downloads.glb_raw_url` | مدل سه‌بعدی بهینه‌شده وب (Meshopt) — نمایش در اپ/سایت |
| `downloads.blend_raw_url` | سورس Blender قابل‌ویرایش — برای ویرایش مهندسی |
| `downloads.preview_raw_url` | رندر استودیویی پیش‌نمایش — fallback و کاتالوگ |

قوانین برند و سیستم متریال واحد در بخش `brand_rules_fa` و `master_materials` همان JSON آمده است.

---

## تجهیزات موجود (۱۲ مدل از ۷ فایل منبع)

| id | دستگاه | فایل منبع |
|---|---|---|
| `leg-press-45` | پرس پا ۴۵ درجه PuttClub (PC-LEG45-001) — مکانیزم مرجع 1FO086، طراحی و متریال PuttClub | `PUTT_CLUB_LEG_PRESS_45_v1.blend` |
| `press-incline-2x25kg` | پرس سینه شیب‌دار نهایی ۲×۲۵kg (**نسخه نهایی مجاز**) | `PUTT_CLUB_PRESS_INCLINE_2x25kg.blend` |
| `press-flat` | پرس سینه فلت | `PUTT_CLUB_PRESS_FLAT_v1.blend` |
| `press-seated-flat` / `press-seated-incline` / `press-seated-decline` | پرس نشسته فلت/شیب‌دار/دکلاین | `PUTT_CLUB_PRESS_MACHINES_v2.blend` (صحنه‌های 01–03) |
| `press-lying-flat` / `press-lying-incline` | پرس خوابیده فلت/شیب‌دار | همان (صحنه‌های 04–05) |
| `press-decline-power-smith` | دکلاین پاور اسمیت دوطرفه | همان (صحنه 06) |
| `smith-001-with-bench` | اسمیت PC-SMITH-001 + نیمکت PC-BENCH-001 | `PUTT_CLUB_SMITH_v1.blend` |
| `barbells-collection` | هالترهای PC-BAR-014/015/025 | `PUTT_CLUB_BARBELLS_v1.blend` |
| `plates-collection` | صفحات PC-PLATE-0125 … 2500 | `PUTT_CLUB_PLATES_v2.blend` |

> Master قدیمی `PUTT_CLUB_TRAINING_LIBRARY_v5.blend` در Drive آرشیو نشده بود؛ دستگاه‌های کابلی آن پس از بازیابی Master به این کتابخانه اضافه می‌شوند.

---

## قوانین ثابت ساخت (برای هر ایجنت)

1. **هویت PuttClub اولویت مطلق دارد.** لوگو هرگز بازطراحی/جایگزین نمی‌شود؛ دقیقاً روی چرم حک/برجسته (`PC_MAT__LEATHER_DEBOSS`) می‌شود.
2. **رنگ لوگو طلایی لاکچری** (`PC_MAT__GOLD_WORDMARK`)؛ یراق و پایپینگ طلایی در همه دستگاه‌ها یکسان.
3. **چرم واحد:** `PC_MAT__LEATHER` با بافت/زبری/ضخامت/دوخت/بازتاب واقعی — Master Material ثابت همه دستگاه‌ها.
4. **قطعات واقعی مجزا:** فریم، پیچ‌ومهره، محور/بلبرینگ/مفصل، کابل/قرقره، دستگیره، وزنه‌ها، ریل/کشویی، پد/صندلی/تکیه‌گاه، قفل و ایمنی.
5. **قابلیت تنظیم واقعی** (نه نمایشی): حرکت با Pivot دقیق و محدودیت مکانیکی؛ مثال: سیم‌کش با Weight Stack واقعی ۵–۱۰۰kg.
6. **ساختار فایل:** کالکشن‌های `GEOMETRY / HARDWARE / MECHANISM / MOVING_PARTS / CONTROLS / BRANDING` برای هر Asset؛ Game-Ready و آمادهٔ Append در Blender.
7. **QA سه‌مرحله‌ای:** Visual Accuracy ← Mechanical Accuracy ← Game Functionality.
> پرس پای ۴۵ درجه با مرجع مکانیکی Panatta 1FO086 اما با طراحی کامل PuttClub ساخته شده است (مدل Panatta از کتابخانه حذف شد).

---

## ساختار مخزن

```
index.html                  # نمایشگاه (GitHub Pages)
data/equipment.json         # مانیفست ایجنت‌ها: فهرست + مشخصات + لینک دانلود
public/models/*.glb         # مدل‌های بهینه‌شده (Meshopt) برای نمایش وب
public/previews/*.png       # رندر استودیویی هر دستگاه
public/logo.png             # لوگوی رسمی PuttClub (شفاف)
assets/source/*.blend       # سورس Blender قابل‌ویرایش (۷ فایل)
assets_meta.json            # متادیتای خروجی (ابعاد اندازه‌گیری‌شده، صحنه، حجم)
vendor/                     # Three.js محلی — سایت بدون CDN خارجی هم کار می‌کند
tools/                      # اسکریپت‌های خروجی Blender (export_library2.py)
```

## افزودن دستگاه جدید

1. دستگاه را در Blender با Master Materialها و ساختار کالکشن بالا بسازید.
2. خروجی بگیرید: GLB (بدون دوربین/نور) + رندر پیش‌نمایش استودیویی؛ فایل را با Meshopt بهینه کنید:
   `gltf-transform optimize in.glb out.glb --compress meshopt`
3. یک ورودی کامل به `data/equipment.json` اضافه کنید (`id` یکتا، مشخصات، ابعاد اندازه‌گیری‌شده، QA).
4. کامیت و پوش کنید؛ سایت و ایجنت‌ها خودکار آن را می‌بینند.

## اجرای محلی

```bash
python3 -m http.server 8000
# http://localhost:8000
```

اسکریپت خروجی از روی فایل‌های `.blend` (پوشه `google_drive/` در محیط ساخت):
`blender -b --python tools/export_library2.py`

---

*PuttClub — یک کمپانی، یک سیستم ساخت، یک هویت.*

## Master Library (one comprehensive Blender file)

`assets/source/PUTT_CLUB_MASTER_LIBRARY_v1.blend` is the single working master:
all equipment assets + ONE canonical material library (`PC_MAT__*`) + reusable
component masters — canonical plates `PC-PLATE-0125..2500` and barbells
`PC-BAR-014/015/025` (collection-instanced everywhere, exactly like the original
files), bench seat/backrest copies and handle/grip copies in the LIB staging row.
Build new machines by duplicating LIB instances/copies under a new
`PC_ROOT__<ID>`; never rebuild a plate, barbell, pad or grip from primitives.
The same master file is archived in Google Drive (project folder
`1wigRPLYKn_XvPzRz8hBit9bg-fyPPJG5`).

**LEG PRESS 45° (PC-LEG45-001) v6** is an engineering reconstruction inside this
master, dimensioned from commercial-class references (Signature Series / PL7318 /
GC-5081) and the reference photo, built component-by-component: 45° twin chrome
linear rails (1.75 m) with housings travelling with the sled, REAL keyframed sled
travel (frames 1–90, 0.50 m, verified 0.500 m; rest pose upper-rail with 0.72 m
hip→footplate), ribbed footplate facing the seat with grab bar. Seat and backrest
are REAL PC-BENCH-001 pad copies from this library (shared mesh data: contoured
leather, stitching, gold piping, debossed logo, captive screws) — exactly like
every other PuttClub machine; transport wheels are real BENCH wheel groups.
Empty loading/storage horns, gold placard wordmark. UNLOADED and character-ready
(CHAR points; root props: 3.1 N/kg, 35 kg tare, 480 kg max plate). Earlier
v2–v5 builds were deleted completely.
