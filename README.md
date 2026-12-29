Last updated: 2026-12-07

# مكتبة avro_validator للغة APL

مكتبة avro_validator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `avro_validator`.

## التثبيت

```
عمار مكتبة تحميل avro_validator
```

أو من داخل مشروعك:

```apl
استورد avro_validator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `avro_validator`، فلازم تكون متسطبة:

```
pip install avro-validator
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 50، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `افرو_فاليداتور_افرو_أنواع_اتحاد_نوع` | `avro_validator.avro_types.UnionType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_اتحاد_نوع_بويلد` | `avro_validator.avro_types.UnionType.build` | دالة |
| `افرو_فاليداتور_افرو_أنواع_اتحاد_نوع_تشيك_نوع` | `avro_validator.avro_types.UnionType.check_type` | دالة |
| `افرو_فاليداتور_افرو_أنواع_اتحاد_نوع_فاليدات` | `avro_validator.avro_types.UnionType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_اري_نوع` | `avro_validator.avro_types.ArrayType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_اري_نوع_بويلد` | `avro_validator.avro_types.ArrayType.build` | دالة |
| `افرو_فاليداتور_افرو_أنواع_اري_نوع_فاليدات` | `avro_validator.avro_types.ArrayType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_بايتات_نوع` | `avro_validator.avro_types.BytesType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_بايتات_نوع_فاليدات` | `avro_validator.avro_types.BytesType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_بولين_نوع` | `avro_validator.avro_types.BooleanType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_بولين_نوع_فاليدات` | `avro_validator.avro_types.BooleanType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ثابت_نوع` | `avro_validator.avro_types.FixedType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ثابت_نوع_بويلد` | `avro_validator.avro_types.FixedType.build` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ثابت_نوع_فاليدات` | `avro_validator.avro_types.FixedType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_داوبل_نوع` | `avro_validator.avro_types.DoubleType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_داوبل_نوع_تشيك_نوع` | `avro_validator.avro_types.DoubleType.check_type` | دالة |
| `افرو_فاليداتور_افرو_أنواع_داوبل_نوع_فاليدات` | `avro_validator.avro_types.DoubleType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ريكورد_نوع` | `avro_validator.avro_types.RecordType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_بويلد` | `avro_validator.avro_types.RecordType.build` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_فاليدات` | `avro_validator.avro_types.RecordType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_فاليدات_ويثاوت_ريسينج` | `avro_validator.avro_types.RecordType.validate_without_raising` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_فيلد` | `avro_validator.avro_types.RecordTypeField` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_فيلد_بويلد` | `avro_validator.avro_types.RecordTypeField.build` | دالة |
| `افرو_فاليداتور_افرو_أنواع_صحيح_نوع` | `avro_validator.avro_types.IntType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_صحيح_نوع_تشيك_نوع` | `avro_validator.avro_types.IntType.check_type` | دالة |
| `افرو_فاليداتور_افرو_أنواع_صحيح_نوع_فاليدات` | `avro_validator.avro_types.IntType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_طبّق_نوع` | `avro_validator.avro_types.MapType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_طبّق_نوع_بويلد` | `avro_validator.avro_types.MapType.build` | دالة |
| `افرو_فاليداتور_افرو_أنواع_طبّق_نوع_فاليدات` | `avro_validator.avro_types.MapType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_عشري_نوع` | `avro_validator.avro_types.FloatType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_عشري_نوع_تشيك_نوع` | `avro_validator.avro_types.FloatType.check_type` | دالة |
| `افرو_فاليداتور_افرو_أنواع_عشري_نوع_فاليدات` | `avro_validator.avro_types.FloatType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_كومبليكس_نوع` | `avro_validator.avro_types.ComplexType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_لونج_نوع` | `avro_validator.avro_types.LongType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_لونج_نوع_تشيك_نوع` | `avro_validator.avro_types.LongType.check_type` | دالة |
| `افرو_فاليداتور_افرو_أنواع_لونج_نوع_فاليدات` | `avro_validator.avro_types.LongType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_نص_نوع` | `avro_validator.avro_types.StringType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_نص_نوع_فاليدات` | `avro_validator.avro_types.StringType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_نوع` | `avro_validator.avro_types.Type` | دالة |
| `افرو_فاليداتور_افرو_أنواع_نوع_بويلد` | `avro_validator.avro_types.Type.build` | دالة |
| `افرو_فاليداتور_افرو_أنواع_نوع_تشيك_نوع` | `avro_validator.avro_types.Type.check_type` | دالة |
| `افرو_فاليداتور_افرو_أنواع_نوع_فاليدات` | `avro_validator.avro_types.Type.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_نول_نوع` | `avro_validator.avro_types.NullType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_نول_نوع_فاليدات` | `avro_validator.avro_types.NullType.validate` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ينوم_نوع` | `avro_validator.avro_types.EnumType` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ينوم_نوع_بويلد` | `avro_validator.avro_types.EnumType.build` | دالة |
| `افرو_فاليداتور_افرو_أنواع_ينوم_نوع_فاليدات` | `avro_validator.avro_types.EnumType.validate` | دالة |
| `افرو_فاليداتور_ستشيما_ستشيما` | `avro_validator.schema.Schema` | دالة |
| `افرو_فاليداتور_ستشيما_ستشيما_بارس` | `avro_validator.schema.Schema.parse` | دالة |
| `افرو_فاليداتور_كلي_مين` | `avro_validator.cli.main` | دالة |
