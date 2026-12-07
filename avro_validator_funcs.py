"""مولّد تلقائياً — مكتبة avro_validator لـ APL.

مكتبة avro_validator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية avro_validator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AVRO_VALIDATOR_FUNCS = {
    "افرو_فاليداتور_افرو_أنواع_اتحاد_نوع": "avro_validator.avro_types.UnionType",
    "افرو_فاليداتور_افرو_أنواع_اتحاد_نوع_بويلد": "avro_validator.avro_types.UnionType.build",
    "افرو_فاليداتور_افرو_أنواع_اتحاد_نوع_تشيك_نوع": "avro_validator.avro_types.UnionType.check_type",
    "افرو_فاليداتور_افرو_أنواع_اتحاد_نوع_فاليدات": "avro_validator.avro_types.UnionType.validate",
    "افرو_فاليداتور_افرو_أنواع_اري_نوع": "avro_validator.avro_types.ArrayType",
    "افرو_فاليداتور_افرو_أنواع_اري_نوع_بويلد": "avro_validator.avro_types.ArrayType.build",
    "افرو_فاليداتور_افرو_أنواع_اري_نوع_فاليدات": "avro_validator.avro_types.ArrayType.validate",
    "افرو_فاليداتور_افرو_أنواع_بايتات_نوع": "avro_validator.avro_types.BytesType",
    "افرو_فاليداتور_افرو_أنواع_بايتات_نوع_فاليدات": "avro_validator.avro_types.BytesType.validate",
    "افرو_فاليداتور_افرو_أنواع_بولين_نوع": "avro_validator.avro_types.BooleanType",
    "افرو_فاليداتور_افرو_أنواع_بولين_نوع_فاليدات": "avro_validator.avro_types.BooleanType.validate",
    "افرو_فاليداتور_افرو_أنواع_ثابت_نوع": "avro_validator.avro_types.FixedType",
    "افرو_فاليداتور_افرو_أنواع_ثابت_نوع_بويلد": "avro_validator.avro_types.FixedType.build",
    "افرو_فاليداتور_افرو_أنواع_ثابت_نوع_فاليدات": "avro_validator.avro_types.FixedType.validate",
    "افرو_فاليداتور_افرو_أنواع_داوبل_نوع": "avro_validator.avro_types.DoubleType",
    "افرو_فاليداتور_افرو_أنواع_داوبل_نوع_تشيك_نوع": "avro_validator.avro_types.DoubleType.check_type",
    "افرو_فاليداتور_افرو_أنواع_داوبل_نوع_فاليدات": "avro_validator.avro_types.DoubleType.validate",
    "افرو_فاليداتور_افرو_أنواع_ريكورد_نوع": "avro_validator.avro_types.RecordType",
    "افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_بويلد": "avro_validator.avro_types.RecordType.build",
    "افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_فاليدات": "avro_validator.avro_types.RecordType.validate",
    "افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_فاليدات_ويثاوت_ريسينج": "avro_validator.avro_types.RecordType.validate_without_raising",
    "افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_فيلد": "avro_validator.avro_types.RecordTypeField",
    "افرو_فاليداتور_افرو_أنواع_ريكورد_نوع_فيلد_بويلد": "avro_validator.avro_types.RecordTypeField.build",
    "افرو_فاليداتور_افرو_أنواع_صحيح_نوع": "avro_validator.avro_types.IntType",
    "افرو_فاليداتور_افرو_أنواع_صحيح_نوع_تشيك_نوع": "avro_validator.avro_types.IntType.check_type",
    "افرو_فاليداتور_افرو_أنواع_صحيح_نوع_فاليدات": "avro_validator.avro_types.IntType.validate",
    "افرو_فاليداتور_افرو_أنواع_طبّق_نوع": "avro_validator.avro_types.MapType",
    "افرو_فاليداتور_افرو_أنواع_طبّق_نوع_بويلد": "avro_validator.avro_types.MapType.build",
    "افرو_فاليداتور_افرو_أنواع_طبّق_نوع_فاليدات": "avro_validator.avro_types.MapType.validate",
    "افرو_فاليداتور_افرو_أنواع_عشري_نوع": "avro_validator.avro_types.FloatType",
    "افرو_فاليداتور_افرو_أنواع_عشري_نوع_تشيك_نوع": "avro_validator.avro_types.FloatType.check_type",
    "افرو_فاليداتور_افرو_أنواع_عشري_نوع_فاليدات": "avro_validator.avro_types.FloatType.validate",
    "افرو_فاليداتور_افرو_أنواع_كومبليكس_نوع": "avro_validator.avro_types.ComplexType",
    "افرو_فاليداتور_افرو_أنواع_لونج_نوع": "avro_validator.avro_types.LongType",
    "افرو_فاليداتور_افرو_أنواع_لونج_نوع_تشيك_نوع": "avro_validator.avro_types.LongType.check_type",
    "افرو_فاليداتور_افرو_أنواع_لونج_نوع_فاليدات": "avro_validator.avro_types.LongType.validate",
    "افرو_فاليداتور_افرو_أنواع_نص_نوع": "avro_validator.avro_types.StringType",
    "افرو_فاليداتور_افرو_أنواع_نص_نوع_فاليدات": "avro_validator.avro_types.StringType.validate",
    "افرو_فاليداتور_افرو_أنواع_نوع": "avro_validator.avro_types.Type",
    "افرو_فاليداتور_افرو_أنواع_نوع_بويلد": "avro_validator.avro_types.Type.build",
    "افرو_فاليداتور_افرو_أنواع_نوع_تشيك_نوع": "avro_validator.avro_types.Type.check_type",
    "افرو_فاليداتور_افرو_أنواع_نوع_فاليدات": "avro_validator.avro_types.Type.validate",
    "افرو_فاليداتور_افرو_أنواع_نول_نوع": "avro_validator.avro_types.NullType",
    "افرو_فاليداتور_افرو_أنواع_نول_نوع_فاليدات": "avro_validator.avro_types.NullType.validate",
    "افرو_فاليداتور_افرو_أنواع_ينوم_نوع": "avro_validator.avro_types.EnumType",
    "افرو_فاليداتور_افرو_أنواع_ينوم_نوع_بويلد": "avro_validator.avro_types.EnumType.build",
    "افرو_فاليداتور_افرو_أنواع_ينوم_نوع_فاليدات": "avro_validator.avro_types.EnumType.validate",
    "افرو_فاليداتور_ستشيما_ستشيما": "avro_validator.schema.Schema",
    "افرو_فاليداتور_ستشيما_ستشيما_بارس": "avro_validator.schema.Schema.parse",
    "افرو_فاليداتور_كلي_مين": "avro_validator.cli.main",
}

AVRO_VALIDATOR_CONSTS = {
}

IMPORT_MODULES = ['avro_validator', 'avro_validator.avro_types', 'avro_validator.cli', 'avro_validator.schema']
IMPORT_CHECK = r"(?<![\w.])(?:avro_validator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AVRO_VALIDATOR_HELP = [
    "# avro_validator - مكتبة avro_validator للغة APL",
]

_AVRO_VALIDATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _avro_validator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AVRO_VALIDATOR_CONSTS:
        return AVRO_VALIDATOR_CONSTS[word]
    if word in AVRO_VALIDATOR_FUNCS:
        return AVRO_VALIDATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AVRO_VALIDATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AVRO_VALIDATOR_TOKEN.sub(_avro_validator_replace, text)
