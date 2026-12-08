"""مولّد تلقائياً — مكتبة euring لـ APL.

مكتبة euring للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية euring، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EURING_FUNCS = {
    "يورينج_أنواع_هل_الفابيتيك": "euring.types.is_alphabetic",
    "يورينج_أنواع_هل_الفانوميريك": "euring.types.is_alphanumeric",
    "يورينج_أنواع_هل_فاليد_نوع": "euring.types.is_valid_type",
    "يورينج_أنواع_هل_نص": "euring.types.is_text",
    "يورينج_أنواع_هل_نوميريك": "euring.types.is_numeric",
    "يورينج_أنواع_هل_نوميريك_سيجنيد": "euring.types.is_numeric_signed",
    "يورينج_أنواع_هل_ينتيجير": "euring.types.is_integer",
    "يورينج_بارسينج_يورينج_ديكود_قيمة": "euring.parsing.euring_decode_value",
    "يورينج_بيانات_لودير_حمّل_بلاك_ديتيلس": "euring.data.loader.load_place_details",
    "يورينج_بيانات_لودير_حمّل_بلاك_طبّق": "euring.data.loader.load_place_map",
    "يورينج_بيانات_لودير_حمّل_تابل": "euring.data.loader.load_table",
    "يورينج_بيانات_لودير_حمّل_سبيسيس_ديتيلس": "euring.data.loader.load_species_details",
    "يورينج_بيانات_لودير_حمّل_سبيسيس_طبّق": "euring.data.loader.load_species_map",
    "يورينج_بيانات_لودير_حمّل_ستشيم_ديتيلس": "euring.data.loader.load_scheme_details",
    "يورينج_بيانات_لودير_حمّل_ستشيم_طبّق": "euring.data.loader.load_scheme_map",
    "يورينج_بيانات_لودير_حمّل_كود_طبّق": "euring.data.loader.load_code_map",
    "يورينج_بيانات_لودير_حمّل_ناميد_كود_طبّق": "euring.data.loader.load_named_code_map",
    "يورينج_بيانات_لودير_حمّل_وثير_ماركس_بيانات": "euring.data.loader.load_other_marks_data",
    "يورينج_بيانات_لودير_نورماليز_كود": "euring.data.loader.normalize_code",
    "يورينج_روليس_اكوراسي_هل_الفا": "euring.rules.accuracy_is_alpha",
    "يورينج_روليس_ريكورد_رول_يرورس": "euring.rules.record_rule_errors",
    "يورينج_روليس_ريكويريس_يورينج_2000_زائد": "euring.rules.requires_euring2000plus",
    "يورينج_روليس_ريكويريس_يورينج_2020": "euring.rules.requires_euring2020",
    "يورينج_روليس_فيلد_اسم_فور_مفتاح": "euring.rules.field_name_for_key",
    "يورينج_روليس_مطابقات_يورينج_2000": "euring.rules.matches_euring2000",
    "يورينج_ريكورد_يورينج_ريكورد": "euring.record.EuringRecord",
    "يورينج_ريكورد_يورينج_ريكورد_إلى_قاموس": "euring.record.EuringRecord.to_dict",
    "يورينج_ريكورد_يورينج_ريكورد_حدّث": "euring.record.EuringRecord.update",
    "يورينج_ريكورد_يورينج_ريكورد_ديكود": "euring.record.EuringRecord.decode",
    "يورينج_ريكورد_يورينج_ريكورد_سيرياليز": "euring.record.EuringRecord.serialize",
    "يورينج_ريكورد_يورينج_ريكورد_ضبط": "euring.record.EuringRecord.set",
    "يورينج_ريكورد_يورينج_ريكورد_فاليدات": "euring.record.EuringRecord.validate",
    "يورينج_ريكورد_يورينج_ريكورد_يكسبورت": "euring.record.EuringRecord.export",
    "يورينج_ريكورد_يورينج_ريكورد_يملك_يرورس": "euring.record.EuringRecord.has_errors",
    "يورينج_فورماتس_فورمات_ديسبلي_اسم": "euring.formats.format_display_name",
    "يورينج_فورماتس_فورمات_هينت": "euring.formats.format_hint",
    "يورينج_فورماتس_نورماليز_فورمات": "euring.formats.normalize_format",
    "يورينج_فورماتس_ونكنون_فورمات_خطأ": "euring.formats.unknown_format_error",
    "يورينج_كوديس_بارس_جيوجرافيكال_كورديناتيس": "euring.codes.parse_geographical_coordinates",
    "يورينج_كوديس_بارس_لاتيتود": "euring.codes.parse_latitude",
    "يورينج_كوديس_بارس_لونجيتود": "euring.codes.parse_longitude",
    "يورينج_كوديس_بارس_ولد_جريتير_كوفيرتس": "euring.codes.parse_old_greater_coverts",
    "يورينج_كوديس_لوكوب_اج": "euring.codes.lookup_age",
    "يورينج_كوديس_لوكوب_برود_حجم": "euring.codes.lookup_brood_size",
    "يورينج_كوديس_لوكوب_بلاك_ديتيلس": "euring.codes.lookup_place_details",
    "يورينج_كوديس_لوكوب_بلاك_كود": "euring.codes.lookup_place_code",
    "يورينج_كوديس_لوكوب_بولوس_اج": "euring.codes.lookup_pullus_age",
    "يورينج_كوديس_لوكوب_تاريخ": "euring.codes.lookup_date",
    "يورينج_كوديس_لوكوب_جيوجرافيكال_كورديناتيس": "euring.codes.lookup_geographical_coordinates",
    "يورينج_كوديس_لوكوب_ديسكريبتيون": "euring.codes.lookup_description",
    "يورينج_كوديس_لوكوب_رينج_رقم": "euring.codes.lookup_ring_number",
    "يورينج_كوديس_لوكوب_رينجينج_ستشيم": "euring.codes.lookup_ringing_scheme",
    "يورينج_كوديس_لوكوب_رينجينج_ستشيم_ديتيلس": "euring.codes.lookup_ringing_scheme_details",
    "يورينج_كوديس_لوكوب_سبيسيس": "euring.codes.lookup_species",
    "يورينج_كوديس_لوكوب_سبيسيس_ديتيلس": "euring.codes.lookup_species_details",
    "يورينج_كوديس_لوكوب_وثير_ماركس": "euring.codes.lookup_other_marks",
    "يورينج_كونفيرتيرس_كونفيرت_يورينج_2000_ريكورد": "euring.converters.convert_euring2000_record",
    "يورينج_كونفيرتيرس_كونفيرت_يورينج_ريكورد": "euring.converters.convert_euring_record",
    "يورينج_كونفيرتيرس_كونفيرت_يورينج_ريكورد_بيانات": "euring.converters.convert_euring_record_data",
    "يورينج_مين_ديكود": "euring.main.decode",
    "يورينج_مين_فاليدات_ريكورد": "euring.main.validate_record",
    "يورينج_مين_فرّغ": "euring.main.dump",
    "يورينج_مين_كونفيرت": "euring.main.convert",
    "يورينج_مين_لوكوب": "euring.main.lookup",
    "يورينج_مين_مين": "euring.main.main",
    "يورينج_وتيلس_يورينج_دمس_إلى_عشري": "euring.utils.euring_dms_to_float",
    "يورينج_وتيلس_يورينج_سبيسيس_يكسبورت_فورمات": "euring.utils.euring_species_export_format",
    "يورينج_وتيلس_يورينج_ستشيم_يكسبورت_فورمات": "euring.utils.euring_scheme_export_format",
    "يورينج_وتيلس_يورينج_عشري_إلى_دمس": "euring.utils.euring_float_to_dms",
    "يورينج_وتيلس_يورينج_كورد_إلى_دمس": "euring.utils.euring_coord_to_dms",
    "يورينج_وتيلس_يورينج_لات_إلى_دمس": "euring.utils.euring_lat_to_dms",
    "يورينج_وتيلس_يورينج_لنج_إلى_دمس": "euring.utils.euring_lng_to_dms",
    "يورينج_وتيلس_يورينج_يدينتيفيكاتيون_ديسبلي_فورمات": "euring.utils.euring_identification_display_format",
    "يورينج_وتيلس_يورينج_يدينتيفيكاتيون_يكسبورت_فورمات": "euring.utils.euring_identification_export_format",
    "يورينج_يكسيبتيونس_يورينج_استثناء": "euring.exceptions.EuringException",
    "يورينج_يكسيبتيونس_يورينج_بارس_استثناء": "euring.exceptions.EuringParseException",
}

EURING_CONSTS = {
    "يورينج_TYPE_TEXT": "euring.TYPE_TEXT",
    "يورينج_TYPE_الفابيتيك": "euring.TYPE_ALPHABETIC",
    "يورينج_TYPE_الفانوميريك": "euring.TYPE_ALPHANUMERIC",
    "يورينج_TYPE_نوميريك": "euring.TYPE_NUMERIC",
    "يورينج_TYPE_نوميريك_سيجنيد": "euring.TYPE_NUMERIC_SIGNED",
    "يورينج_TYPE_ينتيجير": "euring.TYPE_INTEGER",
    "يورينج_أنواع_RE_TEXT": "euring.types.RE_TEXT",
    "يورينج_أنواع_RE_الفابيتيك": "euring.types.RE_ALPHABETIC",
    "يورينج_أنواع_RE_الفانوميريك": "euring.types.RE_ALPHANUMERIC",
    "يورينج_أنواع_RE_نوميريك": "euring.types.RE_NUMERIC",
    "يورينج_أنواع_RE_نوميريك_سيجنيد": "euring.types.RE_NUMERIC_SIGNED",
    "يورينج_أنواع_RE_ينتيجير": "euring.types.RE_INTEGER",
    "يورينج_أنواع_TYPE_TEXT": "euring.types.TYPE_TEXT",
    "يورينج_أنواع_TYPE_الفابيتيك": "euring.types.TYPE_ALPHABETIC",
    "يورينج_أنواع_TYPE_الفانوميريك": "euring.types.TYPE_ALPHANUMERIC",
    "يورينج_أنواع_TYPE_نوميريك": "euring.types.TYPE_NUMERIC",
    "يورينج_أنواع_TYPE_نوميريك_سيجنيد": "euring.types.TYPE_NUMERIC_SIGNED",
    "يورينج_أنواع_TYPE_ينتيجير": "euring.types.TYPE_INTEGER",
    "يورينج_روليس_فورمات_يورينج20": "euring.rules.FORMAT_EURING2000",
    "يورينج_روليس_فورمات_يورينج2020": "euring.rules.FORMAT_EURING2020",
    "يورينج_روليس_فورمات_يورينج20بلوس": "euring.rules.FORMAT_EURING2000PLUS",
    "يورينج_ريكورد_فورمات_JSON": "euring.record.FORMAT_JSON",
    "يورينج_ريكورد_فورمات_يورينج20": "euring.record.FORMAT_EURING2000",
    "يورينج_ريكورد_فورمات_يورينج2020": "euring.record.FORMAT_EURING2020",
    "يورينج_ريكورد_فورمات_يورينج20بلوس": "euring.record.FORMAT_EURING2000PLUS",
    "يورينج_فورمات_JSON": "euring.FORMAT_JSON",
    "يورينج_فورمات_يورينج20": "euring.FORMAT_EURING2000",
    "يورينج_فورمات_يورينج2020": "euring.FORMAT_EURING2020",
    "يورينج_فورمات_يورينج20بلوس": "euring.FORMAT_EURING2000PLUS",
    "يورينج_فورماتس_فورمات_JSON": "euring.formats.FORMAT_JSON",
    "يورينج_فورماتس_فورمات_يورينج20": "euring.formats.FORMAT_EURING2000",
    "يورينج_فورماتس_فورمات_يورينج2020": "euring.formats.FORMAT_EURING2020",
    "يورينج_فورماتس_فورمات_يورينج20بلوس": "euring.formats.FORMAT_EURING2000PLUS",
    "يورينج_فيلدس_SPEC_مانوال": "euring.fields.SPEC_MANUAL",
    "يورينج_فيلدس_TYPE_TEXT": "euring.fields.TYPE_TEXT",
    "يورينج_فيلدس_TYPE_الفابيتيك": "euring.fields.TYPE_ALPHABETIC",
    "يورينج_فيلدس_TYPE_الفانوميريك": "euring.fields.TYPE_ALPHANUMERIC",
    "يورينج_فيلدس_TYPE_نوميريك": "euring.fields.TYPE_NUMERIC",
    "يورينج_فيلدس_TYPE_نوميريك_سيجنيد": "euring.fields.TYPE_NUMERIC_SIGNED",
    "يورينج_فيلدس_TYPE_ينتيجير": "euring.fields.TYPE_INTEGER",
    "يورينج_كونفيرتيرس_فورمات_يورينج20": "euring.converters.FORMAT_EURING2000",
    "يورينج_كونفيرتيرس_فورمات_يورينج2020": "euring.converters.FORMAT_EURING2020",
    "يورينج_كونفيرتيرس_فورمات_يورينج20بلوس": "euring.converters.FORMAT_EURING2000PLUS",
    "يورينج_مين_فورمات_يورينج2020": "euring.main.FORMAT_EURING2020",
}

IMPORT_MODULES = ['euring', 'euring.codes', 'euring.converters', 'euring.data.loader', 'euring.exceptions', 'euring.fields', 'euring.formats', 'euring.main', 'euring.parsing', 'euring.record', 'euring.rules', 'euring.types', 'euring.utils']
IMPORT_CHECK = r"(?<![\w.])(?:euring)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EURING_HELP = [
    "# euring - مكتبة euring للغة APL",
]

_EURING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _euring_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EURING_CONSTS:
        return EURING_CONSTS[word]
    if word in EURING_FUNCS:
        return EURING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EURING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EURING_TOKEN.sub(_euring_replace, text)
