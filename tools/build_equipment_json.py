"""Build data/equipment.json for the PuttClub portable library from assets_meta.json + handwritten engineering data."""
import json, os

REPO = "/home/user/puttclub-3d-library"
with open(os.path.join(REPO, "assets_meta.json"), encoding="utf-8") as f:
    meta = {m["id"]: m for m in json.load(f)}

RAW = "https://raw.githubusercontent.com/babakmoradvand-lab/puttclub-3d-library/main"

MASTER_MATERIALS = [
    {"id": "PC_MAT__LEATHER", "fa": "چرم لاکچری PuttClub", "note": "بافت، زبری، ضخامت، دوخت، انعطاف و بازتاب واقعی"},
    {"id": "PC_MAT__LEATHER_DEBOSS", "fa": "حک برجسته لوگو روی چرم", "note": "لوگو دقیقاً روی چرم حک/برجسته می‌شود؛ Master Material ثابت همه دستگاه‌ها"},
    {"id": "PC_MAT__GOLD_WORDMARK", "fa": "طلایی لاکچری لوگو", "note": "رنگ طلایی رسمی لوگو و تایپ‌فیس بدنه"},
    {"id": "PC_MAT__GOLD_PIPING", "fa": "نوار طلایی دوخت و لبه", "note": "پایپینگ طلایی دور پدها و صندلی"},
    {"id": "PC_MAT__GOLD_HARDWARE", "fa": "یراق طلایی", "note": "دستگیره‌ها، بست‌ها و جزئیات فلزی طلایی"},
    {"id": "PC_MAT__FOREST_METAL", "fa": "فلز سبز جنگلی بدنه", "note": "پوشش پودری سبز تیره برند"},
    {"id": "PC_MAT__FRAME", "fa": "فریم", "note": "فولاد سازه‌ای"},
    {"id": "PC_MAT__RUBBER", "fa": "لاستیک", "note": "پایه‌ها، دستگیره‌ها و کف‌پوش"},
    {"id": "PC_MAT__STITCH", "fa": "دوخت", "note": "دوخت تزئینی روی چرم"},
    {"id": "PC_MAT__LINING", "fa": "آستر", "note": ""},
    {"id": "PC_MAT__FASTENERS", "fa": "پیچ و مهره", "note": "بست‌های واقعی مجزا"},
]

def entry(id_, name_fa, name_en, category, status, desc, specs, components, qa, extra_materials=None):
    m = meta.get(id_, {})
    mats = [x["id"] for x in MASTER_MATERIALS]
    if extra_materials:
        mats = extra_materials + [x for x in mats if x not in extra_materials]
    bbox = m.get("bbox_size_m")
    return {
        "id": id_,
        "name_fa": name_fa,
        "name_en": name_en,
        "category": category,
        "status": status,
        "description_fa": desc,
        "specs": specs,
        "measured_size_m": {"x": bbox[0], "y": bbox[1], "z": bbox[2]} if bbox else None,
        "measured_note_fa": "ابعاد اندازه‌گیری‌شده از خود مدل سه‌بعدی (طول × عرض × ارتفاع، متر).",
        "components": components,
        "materials": mats,
        "qa": qa,
        "files": {
            "glb": f"public/models/{id_}.glb",
            "preview": f"public/previews/{id_}.png",
            "blend_source": f"assets/source/{m.get('blend_file','')}",
            "blend_scene": m.get("scene"),
        },
        "downloads": {
            "glb_raw_url": f"{RAW}/public/models/{id_}.glb",
            "blend_raw_url": f"{RAW}/assets/source/{m.get('blend_file','')}",
            "preview_raw_url": f"{RAW}/public/previews/{id_}.png",
        },
    }

PRESS_QA = "QA تاریخی v4: ۱۱۵۲ پوز، خطای بستار ≤ 5.8e-7 m، ۷ اینستنس صفحه در هر دستگاه — PASS"

equipment = [
    entry("panatta-1fo086", "پرس پا ۴۵ درجه پاناتا 1FO086", "Panatta 1FO086 Leg Press 45°", "پرس پا", "مرجع مهندسی تأییدشده",
          "مدل مهندسی دقیق دستگاه پرس پای ۴۵ درجه Panatta 1FO086 به‌عنوان مرجع نیرو و مکانیزم کتابخانه PuttClub. رابط خطی ۴۵° با کورس ۰٫۶۵ متر؛ نیروی هر کیلوگرم بار 3.46717 N/kg محاسبه شده و در تمامینه‌های نیرو (0/25/100/820 kg) آزمون شده است.",
          {"ابعاد سازنده (m)": "1.65 × 2.6 × 1.85", "وزن دستگاه (kg)": 310, "بار شروع (kg)": 80, "حداکثر بار (kg)": 900,
           "کورس حرکت (m)": 0.65, "ضریب نیرو (N/kg)": 3.46717, "نیرو در 820kg صفحه (N)": 3120.46},
          ["ریل خطی ۴۵ درجه", "سکوی پا", "صندلی و تکیه‌گاه", "گاری متحرک صفحات", "دو توقف ایمنی", "نگهدارنده صفحه", "نمایش بردارهای نیرو"],
          "22 PASS / 0 FAIL — TEST_RESULTS_FA و QA_RESULTS_1FO086",
          extra_materials=["PC_MAT__PANATTA_STEEL", "PC_MAT__PANATTA_GRAPHITE", "PC_MAT__PANATTA_UPHOLSTERY", "PC_MAT__PANATTA_SAFETY_RED", "PC_MAT__PANATTA_LABEL"]),
    entry("press-incline-2x25kg", "پرس سینه شیب‌دار نهایی (۲×۲۵ کیلو)", "PuttClub Incline Press — Final 2×25kg", "پرس سینه", "نسخه نهایی مجاز",
          "نسخه نهایی و مجاز پرس شیب‌دار PuttClub: دقیقاً دو اینستنس از صفحه PC-PLATE-2500 روی هالتر PC-BAR-025. نسخه v1 قدیمی در آرشیو Foundation است و استفاده از آن ممنوع است.",
          {"صفحه‌ها": "2 × PC-PLATE-2500 (25 kg)", "هالتر": "PC-BAR-025"},
          ["فریم پرس شیب‌دار", "نیمکت شیب‌دار چرمی", "بازوهای متحرک", "هالتر PC-BAR-025", "دو صفحه ۲۵ کیلو با حک لوگو", "دوخت و پایپینگ طلایی"],
          PRESS_QA),
    entry("press-flat", "پرس سینه فلت", "PuttClub Flat Press", "پرس سینه", "ساخته‌شده",
          "پرس سینه فلت سری PuttClub با هالتر PC-BAR-025 و صفحه PC-PLATE-2000؛ چرم لاکچری سبز جنگلی، لوگوی طلایی حک‌شده روی پد و یراق طلایی.",
          {"هالتر": "PC-BAR-025", "صفحه": "PC-PLATE-2000 (20 kg)"},
          ["فریم", "نیمکت فلت چرمی", "بازوهای متحرک", "هالتر", "صفحه ۲۰ کیلو"],
          PRESS_QA),
    entry("press-seated-flat", "پرس سینه نشسته فلت", "Seated Chest Press — Flat", "پرس سینه", "ساخته‌شده",
          "پرس سینه نشسته در حالت فلت از خانواده PC-MC؛ حرکت بازوها با مفصل واقعی و قفل ایمنی، صندلی چرمی با حک لوگوی PuttClub.",
          {"خانواده": "PC-MC-SEATED-FLAT"}, ["فریم", "صندلی چرمی", "بازوهای متحرک دوطرفه", "دستگیره‌ها", "سیستم صفحه"], PRESS_QA),
    entry("press-seated-incline", "پرس سینه نشسته شیب‌دار", "Seated Chest Press — Incline", "پرس سینه", "ساخته‌شده",
          "پرس سینه نشسته شیب‌دار PC-MC-SEATED-INCLINE با همان سیستم متریال و لوگوی یکپارچه PuttClub.",
          {"خانواده": "PC-MC-SEATED-INCLINE"}, ["فریم", "صندلی چرمی", "بازوهای متحرک", "دستگیره‌ها", "سیستم صفحه"], PRESS_QA),
    entry("press-seated-decline", "پرس سینه نشسته دکلاین", "Seated Chest Press — Decline", "پرس سینه", "ساخته‌شده",
          "پرس سینه نشسته دکلاین PC-MC-SEATED-DECLINE از خانواده دستگاه‌های پرس چندحالته PuttClub.",
          {"خانواده": "PC-MC-SEATED-DECLINE"}, ["فریم", "صندلی چرمی", "بازوهای متحرک", "دستگیره‌ها", "سیستم صفحه"], PRESS_QA),
    entry("press-lying-flat", "پرس سینه خوابیده فلت", "Lying Chest Press — Flat", "پرس سینه", "ساخته‌شده",
          "پرس سینه خوابیده فلت PC-MC-LYING-FLAT؛ نیمکت چرمی کامل با حک لوگو و پایپینگ طلایی.",
          {"خانواده": "PC-MC-LYING-FLAT"}, ["فریم", "نیمکت چرمی", "بازوهای متحرک", "دستگیره‌ها", "سیستم صفحه"], PRESS_QA),
    entry("press-lying-incline", "پرس سینه خوابیده شیب‌دار", "Lying Chest Press — Incline", "پرس سینه", "ساخته‌شده",
          "پرس سینه خوابیده شیب‌دار PC-MC-LYING-INCLINE با زاویه شیب مهندسی‌شده و حرکت واقعی بازوها.",
          {"خانواده": "PC-MC-LYING-INCLINE"}, ["فریم", "نیمکت شیب‌دار چرمی", "بازوهای متحرک", "دستگیره‌ها", "سیستم صفحه"], PRESS_QA),
    entry("press-decline-power-smith", "پرس دکلاین پاور اسمیت دوطرفه", "Decline Power Smith Dual", "پرس سینه", "ساخته‌شده",
          "پرس دکلاین پاور اسمیت دوطرفه PuttClub (صحنه ۰۶ خانواده پرس) با ریل‌های راهنمای طلایی و سیستم ایمنی چندنقطه‌ای.",
          {"خانواده": "PC-MC-DECLINE-POWER-SMITH"}, ["فریم اسمیت", "ریل راهنما", "بازوهای دوطرفه", "قفل‌های ایمنی", "سیستم صفحه"], PRESS_QA),
    entry("smith-001-with-bench", "اسمیت PC-SMITH-001 + نیمکت PC-BENCH-001", "Smith PC-SMITH-001 + Bench PC-BENCH-001", "اسمیت و نیمکت", "ساخته‌شده",
          "دستگاه اسمیت PC-SMITH-001 به‌همراه نیمکت قابل تنظیم PC-BENCH-001؛ پشتی و نشیمن چرم کانتور سبز جنگلی با دوخت و نوار طلایی و حک برجسته لوگوی PuttClub روی پشتی — نمونه کامل سیستم هویت یکپارچه برند.",
          {"اسمیت": "PC-SMITH-001", "نیمکت": "PC-BENCH-001", "چرم": "کانتور، سبز جنگلی، حک لوگو"},
          ["فریم اسمیت", "ریل و بلبرینگ خطی", "قلاب‌های ایمنی چندارتفاعی", "هالتر راهنما", "نیمکت: پشتی و نشیمن چرمی کانتور", "دوخت و پایپینگ طلایی", "حک لوگو روی پشتی"],
          "ساخته‌شده در PUTT_CLUB_SMITH_v1.blend؛ نیمکت PC-BENCH-001 قابل استفاده مستقل در کتابخانه"),
    entry("barbells-collection", "مجموعه هالترهای PuttClub", "PuttClub Barbells Collection", "هالتر و صفحات", "ساخته‌شده",
          "سه هالتر استاندارد PuttClub: PC-BAR-014، PC-BAR-015 و PC-BAR-025 با میل‌گرد کرم، نرلینگ واقعی و کالیفر/نوار طلایی حکاکی‌شده.",
          {"مدل‌ها": "PC-BAR-014 / PC-BAR-015 / PC-BAR-025", "جنس میل": "کروم + نرلینگ"},
          ["هالتر ۱۴", "هالتر ۱۵", "هالتر ۲۵", "کالیفرها با نوار طلایی", "نرلینگ مرکزی و کناری"],
          "در PUTT_CLUB_BARBELLS_v1.blend؛ صحنه مستقل قابل آپند در Blender"),
    entry("plates-collection", "مجموعه صفحات وزنه PuttClub", "PuttClub Weight Plates Collection", "هالتر و صفحات", "ساخته‌شده",
          "کتابخانه کامل صفحات وزنه PuttClub از ۱٫۲۵ تا ۲۵ کیلوگرم (PC-PLATE-0125 تا PC-PLATE-2500) با حک لوگوی طلایی — مرجع واحد همه دستگاه‌های صفحه‌خور.",
          {"وزن‌ها (kg)": "1.25 / 2.5 / 5 / 10 / 15 / 20 / 25"},
          ["PC-PLATE-0125", "PC-PLATE-0250", "PC-PLATE-0500", "PC-PLATE-1000", "PC-PLATE-1500", "PC-PLATE-2000", "PC-PLATE-2500"],
          "در PUTT_CLUB_PLATES_v2.blend؛ متریال اختصاصی هر وزن PC_MAT__PLATE_*_METAL"),
]

data = {
    "library": {
        "name": "PuttClub 3D Equipment Library",
        "version": "1.0.0",
        "description_fa": "کتابخانه قابل‌انتقال تجهیزات PuttClub: مدل سه‌بعدی (GLB بهینه‌شده و سورس Blender)، تصویر پیش‌نمایش، مشخصات مهندسی و لینک دانلود مستقیم برای اپ و ایجنت‌ها. ساخت، دیزاین، متریال و لوگو در همه دستگاه‌ها یک سیستم واحد PuttClub است.",
        "repo": "https://github.com/babakmoradvand-lab/puttclub-3d-library",
        "site": "https://babakmoradvand-lab.github.io/puttclub-3d-library/",
        "manifest": "data/equipment.json",
        "equipment_count": len(equipment),
    },
    "brand_rules_fa": [
        "هویت بصری PuttClub اولویت مطلق دارد؛ لوگو هرگز بازطراحی یا جایگزین نمی‌شود و دقیقاً روی چرم حک/برجسته (Deboss) می‌شود.",
        "رنگ لوگو و تایپ‌فیس: طلایی لاکچری (PC_MAT__GOLD_WORDMARK). یراق و پایپینگ طلایی در همه دستگاه‌ها یکسان است.",
        "چرم همه دستگاه‌ها از یک Master Material واحد (PC_MAT__LEATHER) با بافت/زبری/ضخامت/دوخت/بازتاب واقعی است.",
        "هر دستگاه از قطعات مجزای واقعی ساخته می‌شود: فریم، پیچ‌ومهره، محور/بلبرینگ/مفصل، کابل/قرقره، دستگیره، وزنه، ریل و قفل ایمنی — با ابعاد و جنس سازگار.",
        "قابلیت تنظیم باید واقعی باشد نه نمایشی؛ حرکت قطعات متحرک با Pivot دقیق و محدودیت مکانیکی واقعی.",
        "ساختار فایل: کالکشن‌های GEOMETRY / HARDWARE / MECHANISM / MOVING_PARTS / CONTROLS / BRANDING برای هر Asset.",
    ],
    "master_materials": MASTER_MATERIALS,
    "equipment": equipment,
}

out = os.path.join(REPO, "data", "equipment.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("WROTE", out, "equipment:", len(equipment))
