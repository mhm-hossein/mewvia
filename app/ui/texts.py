"""All user-facing strings, in one place.

Persian is the only locale for now, but the lookup goes through `t()` so adding
a second language later means adding a dict, not touching handlers.
"""

from __future__ import annotations

from app.ui.emoji import EmojiRegistry, em

DEFAULT_LOCALE = "fa"

_FA: dict[str, str] = {
    # ---- generic ----
    "start.greeting": (
        "سلام {name} جان! {wave}\n\n"
        "من <b>Mewvia</b> هستم — جعبه‌ابزار مدیای تلگرام.\n"
        "هر استیکر، گیف، عکس یا ویدیویی بفرست تا برات تبدیلش کنم."
    ),
    "start.pick_action": "یکی از گزینه‌ها رو انتخاب کن:",
    "start.deeplink_convert": (
        "⚡ <b>تبدیل سریع مدیا</b>\n\n"
        "لطفاً عکس، ویدیو، گیف، استیکر یا ویدیومسیج خود را برای ربات بفرستید تا بلافاصله تبدیل شود."
    ),
    "start.deeplink_newpack": (
        "📦 <b>ساخت استیکرپک جدید</b>\n\n"
        "لطفاً عکس، استیکر یا ویدیویی که می‌خواهید اولین استیکر پک جدیدتان باشد را ارسال کنید."
    ),
    "start.deeplink_addpack": (
        "📌 <b>افزودن استیکر به پک {pack_name}</b>\n\n"
        "لطفاً عکس، استیکر یا ویدیوی مورد نظر خود را برای افزودن به این پک ارسال کنید."
    ),
    "common.back": "بازگشت",
    "common.refresh": "رفرش",
    "common.cancel": "لغو",
    "common.next": "بعد »",
    "common.prev": "« قبل",
    "common.done": "انجام شد",
    "common.processing": "در حال پردازش…",
    "common.unknown_command": "این دستور رو نمی‌شناسم. /start رو بزن.",
    "common.page": "{current} / {total}",
    "common.yes": "بله",
    "common.no": "خیر",
    "common.soon": "این بخش در فاز بعدی فعال می‌شود.",
    "common.stale_button": "این دکمه منقضی شده. /start رو بزن.",
    # ---- main menu ----
    "menu.title": "منوی اصلی",
    "menu.admin": "پنل ادمین",
    "menu.help": "راهنما",
    "menu.start_over": "شروع مجدد",
    "menu.placeholder": "یک فایل بفرست یا از منو انتخاب کن…",
    "menu.empty": "هنوز قابلیتی فعال نشده — فاز بعدی مبدل مدیا را اضافه می‌کند.",
    "menu.convert": "تبدیل مدیا",
    "menu.stickerpack": "استیکرپک‌های من",
    "menu.videotools": "ابزارهای ویدیو",
    "menu.audio": "ابزارهای صدا",
    "menu.music_search": "جستجوی موزیک",
    "menu.games": "بازی و سرگرمی",
    "menu.imagetools": "ابزارهای عکس",
    # ---- stickerpack ----
    "spack.title": "<b>استیکرپک‌های من</b>",
    "spack.empty": "شما هنوز هیچ استیکرپکی نساخته‌اید.",
    "spack.delete": "حذف از ربات",
    "spack.deleted": "استیکرپک با موفقیت حذف شد.",
    "spack.delete_confirm": "آیا از حذف استیکرپک <b>{title}</b> اطمینان دارید؟",
    "spack.view": "{title} ({count})",
    # ---- UI showcase (/ui) ----
    "ui.menu_entry": "مدیریت ایموجی‌ها",
    "ui.title": "<b>مدیریت و پیش‌نمایش ایموجی‌های ربات</b>",
    "ui.styles_note": (
        "از این بخش می‌توانید ایموجی پریمیوم یا یونیکد هر اسلات را تغییر دهید.\n"
        "<i>تغییرات بلافاصله در کل ربات اعمال می‌شوند.</i>"
    ),
    "ui.inline_emoji_note": "این خط پیش‌نمایش ایموجی درون متن است.",
    "ui.premium_on": "ایموجی پریمیوم: <b>روشن</b> — {count} از {total} اسلات تنظیم شده.",
    "ui.premium_off": "ایموجی پریمیوم: <b>خاموش</b> — همه‌جا از ایموجی یونیکد استفاده می‌شود.",
    "ui.premium_now_on": "ایموجی پریمیوم روشن شد.",
    "ui.premium_now_off": "ایموجی پریمیوم خاموش شد.",
    "ui.primary": "اصلی",
    "ui.confirm": "تایید",
    "ui.destructive": "حذف",
    "ui.neutral": "بی‌رنگ",
    "ui.edit": "ویرایش",
    "ui.delete": "حذف",
    "ui.toggle_premium": "تغییر وضعیت ایموجی پریمیوم",
    "ui.tapped": "دکمه «{label}» زده شد.",
    "ui.prompt_edit": (
        "ویرایش ایموجی اسلات <code>{slot}</code> ({title})\n\n"
        "مقدار فعلی: {current}\n\n"
        "لطفاً ایموجی جدیدی که می‌خواهی جایگزین شود را بفرست.\n"
        "می‌توانی یک <b>ایموجی پریمیوم</b> یا یک <b>ایموجی عادی یونیکد</b> بفرستی.\n\n"
        "برای انصراف دکمه زیر را بزن."
    ),
    "ui.edit_success": "ایموجی اسلات <code>{slot}</code> با موفقیت تغییر کرد.",
    "ui.edit_cancelled": "ویرایش انصراف داده شد.",
    "ui.edit_invalid": "لطفاً فقط یک ایموجی (پریمیوم یا یونیکد) بفرست.",
    "ui.delete_success": "ایموجی پریمیوم اسلات <code>{slot}</code> حذف شد و به یونیکد افت کرد.",
    # ---- group media assistant ----
    "group.no_reply": (
        "<b>{warning} راهنمای استفاده در گروه</b>\n\n"
        "برای استفاده از ابزارهای مدیا در گروه، لطفاً این دستور را در <b>پاسخ (ریپلای)</b> "
        "به یک عکس، ویدیو، گیف، استیکر، ویدیومسیج یا ویس ارسال کن."
    ),
    "group.unsupported_reply": (
        "<b>❌ مدیا پشتیبانی نمی‌شود</b>\n\n"
        "پیامی که به آن ریپلای کرده‌ای حاوی مدیای قابل پردازش نیست.\n"
        "لطفاً روی عکس، ویدیو، گیف، استیکر، ویدیومسیج، ویس یا موزیک ریپلای کن."
    ),
    "group.panel_title": (
        "<b>🎬 دستیار مدیای Mewvia برای {name}</b>\n\nعملیات مورد نظرت را از دکمه‌های زیر انتخاب کن:"
    ),
    # ---- conversion flow ----
    "convert.choose_target": "فرمت خروجی مورد نظر را انتخاب کن:",
    "convert.guide_body": (
        "<b>تبدیل مدیا در Mewvia</b>\n\n"
        "برای تبدیل هر مدیایی، کافیه فایل خود را "
        "(عکس، ویدیو، گیف، استیکر، ویدیومسیج یا ویس و موزیک) "
        "مستقیماً برای پیشی بفرستی.\n\n"
        "پیشی بلافاصله فرمت‌های خروجی ممکن را با دکمه‌های شیشه‌ای برایت ارسال می‌کنه:)"
    ),
    "target.webp": "استیکر استاتیک (WEBP)",
    "target.webm_sticker": "استیکر ویدیویی (WEBM)",
    "target.png": "عکس (PNG)",
    "target.gif": "گیف (GIF)",
    "target.mp4": "ویدیو (MP4)",
    # ---- text overlay ----
    "text_overlay.prompt_text": (
        "<b>افزودن متن به مدیا</b>\n\nلطفاً متنی که می‌خواهید روی فایل قرار بگیرد را بفرستید:"
    ),
    "text_overlay.menu_title": (
        "<b>تنظیمات متن و استیکرمانی</b>\n\n"
        "• متن: <code>{text}</code>\n"
        "• فونت: <b>{font_name}</b>\n"
        "• سایز: <b>{size_label}</b>\n"
        "• رنگ متن: <b>{color_label}</b>\n"
        "• موقعیت: <b>{pos_label}</b>\n\n"
        "با دکمه‌های زیر می‌توانید فونت، سایز، رنگ و محل متن را تغییر دهید:"
    ),
    "text_overlay.font_vazir": "وزیرمتن (دیفالت)",
    "text_overlay.font_lalezar": "لاله‌زار",
    "text_overlay.font_samim": "صمیم",
    "text_overlay.font_sahel": "ساحل",
    "text_overlay.size_small": "کوچک",
    "text_overlay.size_medium": "متوسط",
    "text_overlay.size_large": "بزرگ",
    "text_overlay.size_xlarge": "خیلی بزرگ",
    "text_overlay.pos_top": "{top} بالا",
    "text_overlay.pos_center": "↔️ وسط",
    "text_overlay.pos_bottom": "{bottom} پایین",
    "text_overlay.render_btn": "ساخت و ارسال",
    # ---- errors (keyed by MewviaError.code) ----
    "error.unknown": "یک خطای پیش‌بینی‌نشده رخ داد. لطفاً بعداً دوباره تلاش کن.",
    "error.media_error": "پردازش این فایل ممکن نشد.",
    "error.unsupported_media": "این نوع فایل پشتیبانی نمی‌شود.",
    "error.probe_failed": "نتوانستم مشخصات این فایل را بخوانم. احتمالاً فایل سالم نیست.",
    "error.conversion_failed": "تبدیل ناموفق بود. یک فایل دیگر امتحان کن.",
    "error.conversion_timeout": "تبدیل بیش از حد طول کشید و متوقف شد.",
    "error.size_limit": "خروجی در محدودیت حجم تلگرام جا نشد.",
    "error.file_too_large": "حجم فایل بیش از حد مجاز است (حداکثر {limit}).",
    "error.duration_too_long": "مدت این فایل بیش از حد مجاز است (حداکثر {limit} ثانیه).",
    "error.throttled": "کمی آرام‌تر! {seconds} ثانیه صبر کن.",
    "error.maintenance": "ربات موقتاً در حال تعمیر است. کمی بعد دوباره سر بزن.",
    # ---- phase 0 diagnostics ----
    "ping.pong": "زنده‌ام!\nتأخیر: <code>{latency_ms} ms</code>",
    "health.title": "<b>وضعیت سیستم</b>",
    "health.section_api": "<b>ارتباط با تلگرام</b>",
    "health.section_runtime": "<b>اجرا</b>",
    "health.section_data": "<b>لایه داده</b>",
}

_CATALOG: dict[str, dict[str, str]] = {"fa": _FA}


def t(key: str, locale: str = DEFAULT_LOCALE, /, **kwargs: object) -> str:
    """Look up `key`; formats with kwargs. Missing keys surface loudly."""
    table = _CATALOG.get(locale) or _CATALOG[DEFAULT_LOCALE]
    template = table.get(key)
    if template is None:
        template = _CATALOG[DEFAULT_LOCALE].get(key)
    if template is None:
        return f"⟨{key}⟩"
    values: dict[str, object] = {
        "wave": em("wave"),
        "warning": em("warning"),
        "top": em("top"),
        "bottom": em("bottom"),
    }
    values.update(kwargs)
    return template.format(**values)


def get_help_body(registry: EmojiRegistry) -> str:
    """Format comprehensive help text with dynamic EmojiRegistry icons."""
    idea = registry.text("idea")
    paw = registry.text("paw")
    bullet = registry.text("bullet")
    gif = registry.text("gif")
    dl = registry.text("download")
    shazam = registry.text("shazam")
    music = registry.text("music")
    video = registry.text("video")
    audio = registry.text("audio")
    pack = registry.text("pack")
    tool = registry.text("tool")
    game = registry.text("game")
    return (
        f"{idea} <b>راهنمای Mewvia</b> {paw}\n\n"
        "پیشی جعبه‌ابزار مدیای توئه. کافیه فایل یا لینک بفرستی — بقیه‌ش با میوویاست.\n\n"
        f"{gif} <b>تبدیل فایل و گیف</b>\n"
        "هر فایلی رو بدون دستور بفرست:\n"
        "• ویدیو ← گیف لوپ کم‌حجم\n"
        "• گیف ← MP4 قابل ذخیره\n"
        "• استیکر متحرک ← گیف، استیکر ساده ← عکس\n"
        "• عکس ← استیکر رسمی تلگرام\n"
        "• گیف یا تکه‌ویدیو ← استیکر متحرک\n\n"
        f"{pack} <b>استیکرپک شخصی</b>\n"
        "استیکرهات رو به پک خودت اضافه کن و با لینک مستقیم پک رسمی بساز.\n\n"
        f"{dl} <b>دانلود از شبکه‌های اجتماعی</b>\n"
        "لینک بفرست، با بهترین کیفیت دانلود می‌شه:\n"
        "یوتیوب، اینستاگرام، تیک‌تاک، توییتر (X)، فیسبوک، ردیت، پینترست، "
        "ساندکلاد، اسپاتیفای و آپارات.\n\n"
        f"{shazam} <b>تشخیص آهنگ</b>\n"
        "روی ویس، ویدیو یا موزیک ریپلای کن و <code>/shazam</code> بزن — "
        "اسم آهنگ، خواننده، دانلود ۳۲۰ و متن ترانه.\n\n"
        f"{music} <b>جستجوی موزیک</b>\n"
        "<code>/music نام آهنگ</code> — سرچ و دانلود مستقیم از اسپاتیفای و ساندکلاد. "
        "توی پی‌وی و گروه هر دو کار می‌کنه.\n\n"
        f"{video} <b>ابزارهای ویدیو</b>\n"
        "• ویدیومسیج گرد (Video Note)\n"
        "• فشرده‌سازی در ۳ سطح\n"
        "• استخراج صدا به MP3، معکوس کردن، بی‌صدا کردن\n\n"
        f"{audio} <b>ابزارهای صدا</b>\n"
        "• ویرایش تگ و کاور آهنگ\n"
        "• تبدیل موزیک ← ویس و برعکس\n"
        "• تغییر سرعت 0.5x تا 2.0x\n\n"
        f"{tool} <b>ادیت عکس</b>\n"
        "• متن روی عکس با فونت‌های وزیر، لاله‌زار و صمیم\n"
        "• واید کردن (پهنش کن!) برای میم\n"
        "• فیلتر رنگی: سیاه‌سفید، نگاتیو، سپیا، بلور\n"
        "• اعمال دسته‌ای چند فیلتر و متن روی یک فایل\n\n"
        f"{game} <b>بازی و سرگرمی</b>\n"
        "چهار بازی، هم تک‌نفره توی پی‌وی هم دونفره توی گروه:\n"
        "• دوز (XO) — سه‌تایی ردیف کن\n"
        "• گل یا پوچ — مخفی کن یا حدس بزن، چهار دست\n"
        "• سنگ، کاغذ، قیچی\n"
        "• چهار در خط — ستون انتخاب کن\n"
        "توی پی‌وی <code>/game</code> بزن، توی گروه <code>/game_xo</code>، "
        "<code>/game_gol</code>، <code>/game_rps</code> یا <code>/game_four</code>. "
        "هر بازی جدول امتیاز خودش رو داره و جمعشون لیگ کلی می‌سازه.\n\n"
        f"{bullet} <b>دستیار مدیا در گروه</b>\n"
        "پیشی رو به گروهت اد کن: لینک مدیا خودکار دانلود می‌شه، "
        "<code>/music</code> سرچ می‌کنه و با ریپلای <code>/media</code> "
        "روی هر فایل منوی کامل ابزارها باز می‌شه."
    )


def has(key: str, locale: str = DEFAULT_LOCALE) -> bool:
    return key in _CATALOG.get(locale, {}) or key in _FA


def error_text(code: str, locale: str = DEFAULT_LOCALE, /, **kwargs: object) -> str:
    """Message for a MewviaError code, falling back to the generic one."""
    key = f"error.{code}"
    if not has(key, locale):
        key = "error.unknown"
        kwargs = {}
    return t(key, locale, **kwargs)
