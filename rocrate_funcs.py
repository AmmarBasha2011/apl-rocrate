"""مولّد تلقائياً — مكتبة rocrate لـ APL.

مكتبة rocrate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rocrate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROCRATE_FUNCS = {
    "روكرات_روكرات_RO_كرات": "rocrate.rocrate.ROCrate",
    "روكرات_روكرات_RO_كرات_أضف": "rocrate.rocrate.ROCrate.add",
    "روكرات_روكرات_RO_كرات_أضف_اكتيون": "rocrate.rocrate.ROCrate.add_action",
    "روكرات_روكرات_RO_كرات_أضف_تري": "rocrate.rocrate.ROCrate.add_tree",
    "روكرات_روكرات_RO_كرات_أضف_تيست_ديفينيتيون": "rocrate.rocrate.ROCrate.add_test_definition",
    "روكرات_روكرات_RO_كرات_أضف_تيست_سويت": "rocrate.rocrate.ROCrate.add_test_suite",
    "روكرات_روكرات_RO_كرات_أضف_تيست_ينستانك": "rocrate.rocrate.ROCrate.add_test_instance",
    "روكرات_روكرات_RO_كرات_أضف_جسونلد": "rocrate.rocrate.ROCrate.add_jsonld",
    "روكرات_روكرات_RO_كرات_أضف_داتاسيت": "rocrate.rocrate.ROCrate.add_dataset",
    "روكرات_روكرات_RO_كرات_أضف_ديريكتوري": "rocrate.rocrate.ROCrate.add_directory",
    "روكرات_روكرات_RO_كرات_أضف_سوبكرات": "rocrate.rocrate.ROCrate.add_subcrate",
    "روكرات_روكرات_RO_كرات_أضف_فورمال_باراميتير": "rocrate.rocrate.ROCrate.add_formal_parameter",
    "روكرات_روكرات_RO_كرات_أضف_ملف": "rocrate.rocrate.ROCrate.add_file",
    "روكرات_روكرات_RO_كرات_أضف_ور_حدّث_جسونلد": "rocrate.rocrate.ROCrate.add_or_update_jsonld",
    "روكرات_روكرات_RO_كرات_أضف_وركفلو": "rocrate.rocrate.ROCrate.add_workflow",
    "روكرات_روكرات_RO_كرات_احذف": "rocrate.rocrate.ROCrate.delete",
    "روكرات_روكرات_RO_كرات_اكتب": "rocrate.rocrate.ROCrate.write",
    "روكرات_روكرات_RO_كرات_اكتب_اضمم": "rocrate.rocrate.ROCrate.write_zip",
    "روكرات_روكرات_RO_كرات_اكتب_ديتاتشيد": "rocrate.rocrate.ROCrate.write_detached",
    "روكرات_روكرات_RO_كرات_اكتب_كرات": "rocrate.rocrate.ROCrate.write_crate",
    "روكرات_روكرات_RO_كرات_تدفق_اضمم": "rocrate.rocrate.ROCrate.stream_zip",
    "روكرات_روكرات_RO_كرات_جلب": "rocrate.rocrate.ROCrate.get",
    "روكرات_روكرات_RO_كرات_جلب_حسب_نوع": "rocrate.rocrate.ROCrate.get_by_type",
    "روكرات_روكرات_RO_كرات_جلب_ينتيتيس": "rocrate.rocrate.ROCrate.get_entities",
    "روكرات_روكرات_RO_كرات_حدّث_جسونلد": "rocrate.rocrate.ROCrate.update_jsonld",
    "روكرات_روكرات_RO_كرات_ديريفيرينك": "rocrate.rocrate.ROCrate.dereference",
    "روكرات_روكرات_RO_كرات_ريسولف_يد": "rocrate.rocrate.ROCrate.resolve_id",
    "روكرات_روكرات_بيك_نوع": "rocrate.rocrate.pick_type",
    "روكرات_روكرات_جلب_فيرسيون": "rocrate.rocrate.get_version",
    "روكرات_روكرات_سوبكرات": "rocrate.rocrate.Subcrate",
    "روكرات_روكرات_سوبكرات_اكتب": "rocrate.rocrate.Subcrate.write",
    "روكرات_روكرات_سوبكرات_تدفق": "rocrate.rocrate.Subcrate.stream",
    "روكرات_روكرات_سوبكرات_جلب_كرات": "rocrate.rocrate.Subcrate.get_crate",
    "روكرات_روكرات_ماك_وركفلو_روكرات": "rocrate.rocrate.make_workflow_rocrate",
    "روكرات_روكرات_هل_بيانات_ينتيتي": "rocrate.rocrate.is_data_entity",
    "روكرات_فوكابس_تيرم_إلى_وري": "rocrate.vocabs.term_to_uri",
    "روكرات_فوكابس_ستشيما_دوك": "rocrate.vocabs.schema_doc",
    "روكرات_كلي_CSV_بارام_نوع": "rocrate.cli.CSVParamType",
    "روكرات_كلي_CSV_بارام_نوع_كونفيرت": "rocrate.cli.CSVParamType.convert",
    "روكرات_كلي_مفتاح_قيمة_بارام_نوع": "rocrate.cli.KeyValueParamType",
    "روكرات_كلي_مفتاح_قيمة_بارام_نوع_كونفيرت": "rocrate.cli.KeyValueParamType.convert",
    "روكرات_موديل_بريفيو_بريفيو": "rocrate.model.preview.Preview",
    "روكرات_موديل_بريفيو_بريفيو_اكتب": "rocrate.model.preview.Preview.write",
    "روكرات_موديل_بريفيو_بريفيو_تدفق": "rocrate.model.preview.Preview.stream",
    "روكرات_موديل_بريفيو_بريفيو_جينيرات_هتمل": "rocrate.model.preview.Preview.generate_html",
    "روكرات_موديل_بيانات_ينتيتي_بيانات_ينتيتي": "rocrate.model.data_entity.DataEntity",
    "روكرات_موديل_بيانات_ينتيتي_بيانات_ينتيتي_اكتب": "rocrate.model.data_entity.DataEntity.write",
    "روكرات_موديل_بيانات_ينتيتي_بيانات_ينتيتي_تدفق": "rocrate.model.data_entity.DataEntity.stream",
    "روكرات_موديل_بيرسون_بيرسون": "rocrate.model.person.Person",
    "روكرات_موديل_تيستديفينيتيون_تيست_ديفينيتيون": "rocrate.model.testdefinition.TestDefinition",
    "روكرات_موديل_تيستسويت_تيست_سويت": "rocrate.model.testsuite.TestSuite",
    "روكرات_موديل_تيستسيرفيك_ترافيس": "rocrate.model.testservice.travis",
    "روكرات_موديل_تيستسيرفيك_تيست_سيرفيك": "rocrate.model.testservice.TestService",
    "روكرات_موديل_تيستسيرفيك_جلب_سيرفيك": "rocrate.model.testservice.get_service",
    "روكرات_موديل_تيستسيرفيك_جيثوب": "rocrate.model.testservice.github",
    "روكرات_موديل_تيستسيرفيك_جينكينس": "rocrate.model.testservice.jenkins",
    "روكرات_موديل_تيستينستانك_تيست_ينستانك": "rocrate.model.testinstance.TestInstance",
    "روكرات_موديل_داتاسيت_داتاسيت": "rocrate.model.dataset.Dataset",
    "روكرات_موديل_داتاسيت_داتاسيت_اكتب": "rocrate.model.dataset.Dataset.write",
    "روكرات_موديل_داتاسيت_داتاسيت_تدفق": "rocrate.model.dataset.Dataset.stream",
    "روكرات_موديل_داتاسيت_داتاسيت_فورمات_يد": "rocrate.model.dataset.Dataset.format_id",
    "روكرات_موديل_روت_داتاسيت_روت_داتاسيت": "rocrate.model.root_dataset.RootDataset",
    "روكرات_موديل_روت_داتاسيت_روت_داتاسيت_فورمات_يد": "rocrate.model.root_dataset.RootDataset.format_id",
    "روكرات_موديل_سوفتواريبليكاتيون_بلانيمو": "rocrate.model.softwareapplication.planemo",
    "روكرات_موديل_سوفتواريبليكاتيون_جلب_اب": "rocrate.model.softwareapplication.get_app",
    "روكرات_موديل_سوفتواريبليكاتيون_سوفتوار_ابليكاتيون": "rocrate.model.softwareapplication.SoftwareApplication",
    "روكرات_موديل_كريتيفيورك_كريتيف_ورك": "rocrate.model.creativework.CreativeWork",
    "روكرات_موديل_كومبوتاتيونالوركفلو_جالاكسي_إلى_مجرد_كول": "rocrate.model.computationalworkflow.galaxy_to_abstract_cwl",
    "روكرات_موديل_كومبوتاتيونالوركفلو_كومبوتاتيونال_وركفلو": "rocrate.model.computationalworkflow.ComputationalWorkflow",
    "روكرات_موديل_كومبوتاتيونالوركفلو_وركفلو": "rocrate.model.computationalworkflow.Workflow",
    "روكرات_موديل_كومبوتاتيونالوركفلو_وركفلو_ديسكريبتيون": "rocrate.model.computationalworkflow.WorkflowDescription",
    "روكرات_موديل_كومبوتيرلانجواج_اوتوسوبميت": "rocrate.model.computerlanguage.autosubmit",
    "روكرات_موديل_كومبوتيرلانجواج_جالاكسي": "rocrate.model.computerlanguage.galaxy",
    "روكرات_موديل_كومبوتيرلانجواج_جلب_لانج": "rocrate.model.computerlanguage.get_lang",
    "روكرات_موديل_كومبوتيرلانجواج_سناكيماك": "rocrate.model.computerlanguage.snakemake",
    "روكرات_موديل_كومبوتيرلانجواج_كنيم": "rocrate.model.computerlanguage.knime",
    "روكرات_موديل_كومبوتيرلانجواج_كول": "rocrate.model.computerlanguage.cwl",
    "روكرات_موديل_كومبوتيرلانجواج_كومبس": "rocrate.model.computerlanguage.compss",
    "روكرات_موديل_كومبوتيرلانجواج_كومبوتير_لانجواج": "rocrate.model.computerlanguage.ComputerLanguage",
    "روكرات_موديل_كومبوتيرلانجواج_نيكستفلو": "rocrate.model.computerlanguage.nextflow",
    "روكرات_موديل_كونتيكستينتيتي_كونتيكست_ينتيتي": "rocrate.model.contextentity.ContextEntity",
    "روكرات_موديل_ملف_ملف": "rocrate.model.file.File",
    "روكرات_موديل_ملف_ملف_اكتب": "rocrate.model.file.File.write",
    "روكرات_موديل_ملف_ملف_تدفق": "rocrate.model.file.File.stream",
    "روكرات_موديل_ملف_ور_دير_ملف_ور_دير": "rocrate.model.file_or_dir.FileOrDir",
    "روكرات_موديل_ميتاداتا_ميتاداتا": "rocrate.model.metadata.Metadata",
    "روكرات_موديل_ميتاداتا_ميتاداتا_اكتب": "rocrate.model.metadata.Metadata.write",
    "روكرات_موديل_ميتاداتا_ميتاداتا_اكتب_ديتاتشيد": "rocrate.model.metadata.Metadata.write_detached",
    "روكرات_موديل_ميتاداتا_ميتاداتا_تدفق": "rocrate.model.metadata.Metadata.stream",
    "روكرات_موديل_ميتاداتا_ميتاداتا_جينيرات": "rocrate.model.metadata.Metadata.generate",
    "روكرات_موديل_ينتيتي_ينتيتي": "rocrate.model.entity.Entity",
    "روكرات_موديل_ينتيتي_ينتيتي_ألحق_إلى": "rocrate.model.entity.Entity.append_to",
    "روكرات_موديل_ينتيتي_ينتيتي_احذف": "rocrate.model.entity.Entity.delete",
    "روكرات_موديل_ينتيتي_ينتيتي_اس_جسونلد": "rocrate.model.entity.Entity.as_jsonld",
    "روكرات_موديل_ينتيتي_ينتيتي_اسحب_عنصراً": "rocrate.model.entity.Entity.popitem",
    "روكرات_موديل_ينتيتي_ينتيتي_امسح": "rocrate.model.entity.Entity.clear",
    "روكرات_موديل_ينتيتي_ينتيتي_بروبيرتيس": "rocrate.model.entity.Entity.properties",
    "روكرات_موديل_ينتيتي_ينتيتي_حدّث": "rocrate.model.entity.Entity.update",
    "روكرات_موديل_ينتيتي_ينتيتي_فورمات_يد": "rocrate.model.entity.Entity.format_id",
    "روكرات_موديل_ينتيتي_ينتيتي_كانونيكال_يد": "rocrate.model.entity.Entity.canonical_id",
    "روكرات_ميتاداتا_اقرأ_ميتاداتا": "rocrate.metadata.read_metadata",
    "روكرات_ميتاداتا_جد_روت_ينتيتي_يد": "rocrate.metadata.find_root_entity_id",
    "روكرات_ميموري_بوفير_ميموري_بوفير": "rocrate.memory_buffer.MemoryBuffer",
    "روكرات_ميموري_بوفير_ميموري_بوفير_اقرأ": "rocrate.memory_buffer.MemoryBuffer.read",
    "روكرات_ميموري_بوفير_ميموري_بوفير_اكتب": "rocrate.memory_buffer.MemoryBuffer.write",
    "روكرات_وتيلس_اس_قائمة": "rocrate.utils.as_list",
    "روكرات_وتيلس_جلب_نورم_قيمة": "rocrate.utils.get_norm_value",
    "روكرات_وتيلس_سوبكلاسيس": "rocrate.utils.subclasses",
    "روكرات_وتيلس_نمط": "rocrate.utils.Mode",
    "روكرات_وتيلس_هل_ورل": "rocrate.utils.is_url",
    "روكرات_وتيلس_والك": "rocrate.utils.walk",
    "روكرات_وتيلس_يسو_نو": "rocrate.utils.iso_now",
}

ROCRATE_CONSTS = {
    "روكرات_روكرات_WROC_بروفيل_BASE": "rocrate.rocrate.WROC_PROFILE_BASE",
    "روكرات_روكرات_WTROC_بروفيل_BASE": "rocrate.rocrate.WTROC_PROFILE_BASE",
    "روكرات_روكرات_WTROC_كونتيكست": "rocrate.rocrate.WTROC_CONTEXT",
    "روكرات_روكرات_افتراضي_WROC_فيرسيون": "rocrate.rocrate.DEFAULT_WROC_VERSION",
    "روكرات_روكرات_افتراضي_WTROC_فيرسيون": "rocrate.rocrate.DEFAULT_WTROC_VERSION",
    "روكرات_روكرات_افتراضي_فيرسيون": "rocrate.rocrate.DEFAULT_VERSION",
    "روكرات_روكرات_باسينام": "rocrate.rocrate.BASENAME",
    "روكرات_روكرات_ليجاسي_باسينام": "rocrate.rocrate.LEGACY_BASENAME",
    "روكرات_موديل_بريفيو_بريفيو_باسينام": "rocrate.model.preview.Preview.BASENAME",
    "روكرات_موديل_تيستسيرفيك_ترافيس_ID": "rocrate.model.testservice.TRAVIS_ID",
    "روكرات_موديل_تيستسيرفيك_جيثوب_ID": "rocrate.model.testservice.GITHUB_ID",
    "روكرات_موديل_تيستسيرفيك_جينكينس_ID": "rocrate.model.testservice.JENKINS_ID",
    "روكرات_موديل_سوفتواريبليكاتيون_بلانيمو_ID": "rocrate.model.softwareapplication.PLANEMO_ID",
    "روكرات_موديل_ميتاداتا_WROC_بروفيل_BASE": "rocrate.model.metadata.WROC_PROFILE_BASE",
    "روكرات_موديل_ميتاداتا_WTROC_بروفيل_BASE": "rocrate.model.metadata.WTROC_PROFILE_BASE",
    "روكرات_موديل_ميتاداتا_WTROC_كونتيكست": "rocrate.model.metadata.WTROC_CONTEXT",
    "روكرات_موديل_ميتاداتا_افتراضي_WROC_فيرسيون": "rocrate.model.metadata.DEFAULT_WROC_VERSION",
    "روكرات_موديل_ميتاداتا_افتراضي_WTROC_فيرسيون": "rocrate.model.metadata.DEFAULT_WTROC_VERSION",
    "روكرات_موديل_ميتاداتا_افتراضي_فيرسيون": "rocrate.model.metadata.DEFAULT_VERSION",
    "روكرات_موديل_ميتاداتا_باسينام": "rocrate.model.metadata.BASENAME",
    "روكرات_موديل_ميتاداتا_ليجاسي_باسينام": "rocrate.model.metadata.LEGACY_BASENAME",
    "روكرات_ميتاداتا_باسينام": "rocrate.metadata.BASENAME",
    "روكرات_ميتاداتا_ليجاسي_باسينام": "rocrate.metadata.LEGACY_BASENAME",
}

IMPORT_MODULES = ['rocrate', 'rocrate.cli', 'rocrate.memory_buffer', 'rocrate.metadata', 'rocrate.model.computationalworkflow', 'rocrate.model.computerlanguage', 'rocrate.model.contextentity', 'rocrate.model.creativework', 'rocrate.model.data_entity', 'rocrate.model.dataset', 'rocrate.model.entity', 'rocrate.model.file', 'rocrate.model.file_or_dir', 'rocrate.model.metadata', 'rocrate.model.person', 'rocrate.model.preview', 'rocrate.model.root_dataset', 'rocrate.model.softwareapplication', 'rocrate.model.testdefinition', 'rocrate.model.testinstance', 'rocrate.model.testservice', 'rocrate.model.testsuite', 'rocrate.rocrate', 'rocrate.utils', 'rocrate.vocabs']
IMPORT_CHECK = r"(?<![\w.])(?:rocrate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROCRATE_HELP = [
    "# rocrate - مكتبة rocrate للغة APL",
]

_ROCRATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rocrate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROCRATE_CONSTS:
        return ROCRATE_CONSTS[word]
    if word in ROCRATE_FUNCS:
        return ROCRATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROCRATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROCRATE_TOKEN.sub(_rocrate_replace, text)
