# مكتبة untangle للغة APL

مكتبة untangle للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `untangle`.

## التثبيت

```
عمار مكتبة تحميل untangle
```

أو من داخل مشروعك:

```apl
استورد untangle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `untangle`، فلازم تكون متسطبة:

```
pip install untangle
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 12، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونتانجل_بارس` | `untangle.parse` | دالة |
| `ونتانجل_هاندلير` | `untangle.Handler` | دالة |
| `ونتانجل_هاندلير_بدء_يليمينت` | `untangle.Handler.startElement` | دالة |
| `ونتانجل_هاندلير_تشاراكتيرس` | `untangle.Handler.characters` | دالة |
| `ونتانجل_هاندلير_نهاية_يليمينت` | `untangle.Handler.endElement` | دالة |
| `ونتانجل_هل_نص` | `untangle.is_string` | دالة |
| `ونتانجل_هل_ورل` | `untangle.is_url` | دالة |
| `ونتانجل_يليمينت` | `untangle.Element` | دالة |
| `ونتانجل_يليمينت_أضف_تشيلد` | `untangle.Element.add_child` | دالة |
| `ونتانجل_يليمينت_أضف_كداتا` | `untangle.Element.add_cdata` | دالة |
| `ونتانجل_يليمينت_جلب_اتريبوت` | `untangle.Element.get_attribute` | دالة |
| `ونتانجل_يليمينت_جلب_يليمينتس` | `untangle.Element.get_elements` | دالة |
