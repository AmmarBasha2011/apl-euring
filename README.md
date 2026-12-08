# مكتبة euring للغة APL

مكتبة euring للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `euring`.

## التثبيت

```
عمار مكتبة تحميل euring
```

أو من داخل مشروعك:

```apl
استورد euring
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `euring`، فلازم تكون متسطبة:

```
pip install euring
```

## الكلمات اللي بتضيفها

**120 عنصراً عربياً** (الدوال: 76، الثوابت: 44).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يورينج_أنواع_هل_الفابيتيك` | `euring.types.is_alphabetic` | دالة |
| `يورينج_أنواع_هل_الفانوميريك` | `euring.types.is_alphanumeric` | دالة |
| `يورينج_أنواع_هل_فاليد_نوع` | `euring.types.is_valid_type` | دالة |
| `يورينج_أنواع_هل_نص` | `euring.types.is_text` | دالة |
| `يورينج_أنواع_هل_نوميريك` | `euring.types.is_numeric` | دالة |
| `يورينج_أنواع_هل_نوميريك_سيجنيد` | `euring.types.is_numeric_signed` | دالة |
| `يورينج_أنواع_هل_ينتيجير` | `euring.types.is_integer` | دالة |
| `يورينج_بارسينج_يورينج_ديكود_قيمة` | `euring.parsing.euring_decode_value` | دالة |
| `يورينج_بيانات_لودير_حمّل_بلاك_ديتيلس` | `euring.data.loader.load_place_details` | دالة |
| `يورينج_بيانات_لودير_حمّل_بلاك_طبّق` | `euring.data.loader.load_place_map` | دالة |
| `يورينج_بيانات_لودير_حمّل_تابل` | `euring.data.loader.load_table` | دالة |
| `يورينج_بيانات_لودير_حمّل_سبيسيس_ديتيلس` | `euring.data.loader.load_species_details` | دالة |
| `يورينج_بيانات_لودير_حمّل_سبيسيس_طبّق` | `euring.data.loader.load_species_map` | دالة |
| `يورينج_بيانات_لودير_حمّل_ستشيم_ديتيلس` | `euring.data.loader.load_scheme_details` | دالة |
| `يورينج_بيانات_لودير_حمّل_ستشيم_طبّق` | `euring.data.loader.load_scheme_map` | دالة |
| `يورينج_بيانات_لودير_حمّل_كود_طبّق` | `euring.data.loader.load_code_map` | دالة |
| `يورينج_بيانات_لودير_حمّل_ناميد_كود_طبّق` | `euring.data.loader.load_named_code_map` | دالة |
| `يورينج_بيانات_لودير_حمّل_وثير_ماركس_بيانات` | `euring.data.loader.load_other_marks_data` | دالة |
| `يورينج_بيانات_لودير_نورماليز_كود` | `euring.data.loader.normalize_code` | دالة |
| `يورينج_روليس_اكوراسي_هل_الفا` | `euring.rules.accuracy_is_alpha` | دالة |
| `يورينج_روليس_ريكورد_رول_يرورس` | `euring.rules.record_rule_errors` | دالة |
| `يورينج_روليس_ريكويريس_يورينج_2000_زائد` | `euring.rules.requires_euring2000plus` | دالة |
| `يورينج_روليس_ريكويريس_يورينج_2020` | `euring.rules.requires_euring2020` | دالة |
| `يورينج_روليس_فيلد_اسم_فور_مفتاح` | `euring.rules.field_name_for_key` | دالة |
| `يورينج_روليس_مطابقات_يورينج_2000` | `euring.rules.matches_euring2000` | دالة |
| `يورينج_ريكورد_يورينج_ريكورد` | `euring.record.EuringRecord` | دالة |
| `يورينج_ريكورد_يورينج_ريكورد_إلى_قاموس` | `euring.record.EuringRecord.to_dict` | دالة |
| `يورينج_ريكورد_يورينج_ريكورد_حدّث` | `euring.record.EuringRecord.update` | دالة |
| `يورينج_ريكورد_يورينج_ريكورد_ديكود` | `euring.record.EuringRecord.decode` | دالة |
| `يورينج_ريكورد_يورينج_ريكورد_سيرياليز` | `euring.record.EuringRecord.serialize` | دالة |
| `يورينج_ريكورد_يورينج_ريكورد_ضبط` | `euring.record.EuringRecord.set` | دالة |
| `يورينج_ريكورد_يورينج_ريكورد_فاليدات` | `euring.record.EuringRecord.validate` | دالة |
| `يورينج_ريكورد_يورينج_ريكورد_يكسبورت` | `euring.record.EuringRecord.export` | دالة |
| `يورينج_ريكورد_يورينج_ريكورد_يملك_يرورس` | `euring.record.EuringRecord.has_errors` | دالة |
| `يورينج_فورماتس_فورمات_ديسبلي_اسم` | `euring.formats.format_display_name` | دالة |
| `يورينج_فورماتس_فورمات_هينت` | `euring.formats.format_hint` | دالة |
| `يورينج_فورماتس_نورماليز_فورمات` | `euring.formats.normalize_format` | دالة |
| `يورينج_فورماتس_ونكنون_فورمات_خطأ` | `euring.formats.unknown_format_error` | دالة |
| `يورينج_كوديس_بارس_جيوجرافيكال_كورديناتيس` | `euring.codes.parse_geographical_coordinates` | دالة |
| `يورينج_كوديس_بارس_لاتيتود` | `euring.codes.parse_latitude` | دالة |
| `يورينج_كوديس_بارس_لونجيتود` | `euring.codes.parse_longitude` | دالة |
| `يورينج_كوديس_بارس_ولد_جريتير_كوفيرتس` | `euring.codes.parse_old_greater_coverts` | دالة |
| `يورينج_كوديس_لوكوب_اج` | `euring.codes.lookup_age` | دالة |
| `يورينج_كوديس_لوكوب_برود_حجم` | `euring.codes.lookup_brood_size` | دالة |
| `يورينج_كوديس_لوكوب_بلاك_ديتيلس` | `euring.codes.lookup_place_details` | دالة |
| `يورينج_كوديس_لوكوب_بلاك_كود` | `euring.codes.lookup_place_code` | دالة |
| `يورينج_كوديس_لوكوب_بولوس_اج` | `euring.codes.lookup_pullus_age` | دالة |
| `يورينج_كوديس_لوكوب_تاريخ` | `euring.codes.lookup_date` | دالة |
| `يورينج_كوديس_لوكوب_جيوجرافيكال_كورديناتيس` | `euring.codes.lookup_geographical_coordinates` | دالة |
| `يورينج_كوديس_لوكوب_ديسكريبتيون` | `euring.codes.lookup_description` | دالة |
| `يورينج_كوديس_لوكوب_رينج_رقم` | `euring.codes.lookup_ring_number` | دالة |
| `يورينج_كوديس_لوكوب_رينجينج_ستشيم` | `euring.codes.lookup_ringing_scheme` | دالة |
| `يورينج_كوديس_لوكوب_رينجينج_ستشيم_ديتيلس` | `euring.codes.lookup_ringing_scheme_details` | دالة |
| `يورينج_كوديس_لوكوب_سبيسيس` | `euring.codes.lookup_species` | دالة |
| `يورينج_كوديس_لوكوب_سبيسيس_ديتيلس` | `euring.codes.lookup_species_details` | دالة |
| `يورينج_كوديس_لوكوب_وثير_ماركس` | `euring.codes.lookup_other_marks` | دالة |
| `يورينج_كونفيرتيرس_كونفيرت_يورينج_2000_ريكورد` | `euring.converters.convert_euring2000_record` | دالة |
| `يورينج_كونفيرتيرس_كونفيرت_يورينج_ريكورد` | `euring.converters.convert_euring_record` | دالة |
| `يورينج_كونفيرتيرس_كونفيرت_يورينج_ريكورد_بيانات` | `euring.converters.convert_euring_record_data` | دالة |
| `يورينج_مين_ديكود` | `euring.main.decode` | دالة |
| `يورينج_مين_فاليدات_ريكورد` | `euring.main.validate_record` | دالة |
| `يورينج_مين_فرّغ` | `euring.main.dump` | دالة |
| `يورينج_مين_كونفيرت` | `euring.main.convert` | دالة |
| `يورينج_مين_لوكوب` | `euring.main.lookup` | دالة |
| `يورينج_مين_مين` | `euring.main.main` | دالة |
| `يورينج_وتيلس_يورينج_دمس_إلى_عشري` | `euring.utils.euring_dms_to_float` | دالة |
| `يورينج_وتيلس_يورينج_سبيسيس_يكسبورت_فورمات` | `euring.utils.euring_species_export_format` | دالة |
| `يورينج_وتيلس_يورينج_ستشيم_يكسبورت_فورمات` | `euring.utils.euring_scheme_export_format` | دالة |
| `يورينج_وتيلس_يورينج_عشري_إلى_دمس` | `euring.utils.euring_float_to_dms` | دالة |
| `يورينج_وتيلس_يورينج_كورد_إلى_دمس` | `euring.utils.euring_coord_to_dms` | دالة |
| `يورينج_وتيلس_يورينج_لات_إلى_دمس` | `euring.utils.euring_lat_to_dms` | دالة |
| `يورينج_وتيلس_يورينج_لنج_إلى_دمس` | `euring.utils.euring_lng_to_dms` | دالة |
| `يورينج_وتيلس_يورينج_يدينتيفيكاتيون_ديسبلي_فورمات` | `euring.utils.euring_identification_display_format` | دالة |
| `يورينج_وتيلس_يورينج_يدينتيفيكاتيون_يكسبورت_فورمات` | `euring.utils.euring_identification_export_format` | دالة |
| `يورينج_يكسيبتيونس_يورينج_استثناء` | `euring.exceptions.EuringException` | دالة |
| `يورينج_يكسيبتيونس_يورينج_بارس_استثناء` | `euring.exceptions.EuringParseException` | دالة |
| `يورينج_TYPE_TEXT` | `euring.TYPE_TEXT` | ثابت |
| `يورينج_TYPE_الفابيتيك` | `euring.TYPE_ALPHABETIC` | ثابت |
| `يورينج_TYPE_الفانوميريك` | `euring.TYPE_ALPHANUMERIC` | ثابت |
| `يورينج_TYPE_نوميريك` | `euring.TYPE_NUMERIC` | ثابت |
| `يورينج_TYPE_نوميريك_سيجنيد` | `euring.TYPE_NUMERIC_SIGNED` | ثابت |
| `يورينج_TYPE_ينتيجير` | `euring.TYPE_INTEGER` | ثابت |
| `يورينج_أنواع_RE_TEXT` | `euring.types.RE_TEXT` | ثابت |
| `يورينج_أنواع_RE_الفابيتيك` | `euring.types.RE_ALPHABETIC` | ثابت |
| `يورينج_أنواع_RE_الفانوميريك` | `euring.types.RE_ALPHANUMERIC` | ثابت |
| `يورينج_أنواع_RE_نوميريك` | `euring.types.RE_NUMERIC` | ثابت |
| `يورينج_أنواع_RE_نوميريك_سيجنيد` | `euring.types.RE_NUMERIC_SIGNED` | ثابت |
| `يورينج_أنواع_RE_ينتيجير` | `euring.types.RE_INTEGER` | ثابت |
| `يورينج_أنواع_TYPE_TEXT` | `euring.types.TYPE_TEXT` | ثابت |
| `يورينج_أنواع_TYPE_الفابيتيك` | `euring.types.TYPE_ALPHABETIC` | ثابت |
| `يورينج_أنواع_TYPE_الفانوميريك` | `euring.types.TYPE_ALPHANUMERIC` | ثابت |
| `يورينج_أنواع_TYPE_نوميريك` | `euring.types.TYPE_NUMERIC` | ثابت |
| `يورينج_أنواع_TYPE_نوميريك_سيجنيد` | `euring.types.TYPE_NUMERIC_SIGNED` | ثابت |
| `يورينج_أنواع_TYPE_ينتيجير` | `euring.types.TYPE_INTEGER` | ثابت |
| `يورينج_روليس_فورمات_يورينج20` | `euring.rules.FORMAT_EURING2000` | ثابت |
| `يورينج_روليس_فورمات_يورينج2020` | `euring.rules.FORMAT_EURING2020` | ثابت |
| `يورينج_روليس_فورمات_يورينج20بلوس` | `euring.rules.FORMAT_EURING2000PLUS` | ثابت |
| `يورينج_ريكورد_فورمات_JSON` | `euring.record.FORMAT_JSON` | ثابت |
| `يورينج_ريكورد_فورمات_يورينج20` | `euring.record.FORMAT_EURING2000` | ثابت |
| `يورينج_ريكورد_فورمات_يورينج2020` | `euring.record.FORMAT_EURING2020` | ثابت |
| `يورينج_ريكورد_فورمات_يورينج20بلوس` | `euring.record.FORMAT_EURING2000PLUS` | ثابت |
| `يورينج_فورمات_JSON` | `euring.FORMAT_JSON` | ثابت |
| `يورينج_فورمات_يورينج20` | `euring.FORMAT_EURING2000` | ثابت |
| `يورينج_فورمات_يورينج2020` | `euring.FORMAT_EURING2020` | ثابت |
| `يورينج_فورمات_يورينج20بلوس` | `euring.FORMAT_EURING2000PLUS` | ثابت |
| `يورينج_فورماتس_فورمات_JSON` | `euring.formats.FORMAT_JSON` | ثابت |
| `يورينج_فورماتس_فورمات_يورينج20` | `euring.formats.FORMAT_EURING2000` | ثابت |
| `يورينج_فورماتس_فورمات_يورينج2020` | `euring.formats.FORMAT_EURING2020` | ثابت |
| `يورينج_فورماتس_فورمات_يورينج20بلوس` | `euring.formats.FORMAT_EURING2000PLUS` | ثابت |
| `يورينج_فيلدس_SPEC_مانوال` | `euring.fields.SPEC_MANUAL` | ثابت |
| `يورينج_فيلدس_TYPE_TEXT` | `euring.fields.TYPE_TEXT` | ثابت |
| `يورينج_فيلدس_TYPE_الفابيتيك` | `euring.fields.TYPE_ALPHABETIC` | ثابت |
| `يورينج_فيلدس_TYPE_الفانوميريك` | `euring.fields.TYPE_ALPHANUMERIC` | ثابت |
| `يورينج_فيلدس_TYPE_نوميريك` | `euring.fields.TYPE_NUMERIC` | ثابت |
| `يورينج_فيلدس_TYPE_نوميريك_سيجنيد` | `euring.fields.TYPE_NUMERIC_SIGNED` | ثابت |
| `يورينج_فيلدس_TYPE_ينتيجير` | `euring.fields.TYPE_INTEGER` | ثابت |
| `يورينج_كونفيرتيرس_فورمات_يورينج20` | `euring.converters.FORMAT_EURING2000` | ثابت |
| `يورينج_كونفيرتيرس_فورمات_يورينج2020` | `euring.converters.FORMAT_EURING2020` | ثابت |
| `يورينج_كونفيرتيرس_فورمات_يورينج20بلوس` | `euring.converters.FORMAT_EURING2000PLUS` | ثابت |
| `يورينج_مين_فورمات_يورينج2020` | `euring.main.FORMAT_EURING2020` | ثابت |
