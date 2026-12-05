"""مولّد تلقائياً — مكتبة oso_cloud لـ APL.

مكتبة oso_cloud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oso_cloud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSO_CLOUD_FUNCS = {
    "وسو_كلاود_أنواع_قيمة": "oso_cloud.types.Value",
    "وسو_كلاود_أنواع_قيمة_من_نوع": "oso_cloud.types.ValueOfType",
    "وسو_كلاود_أنواع_يكسبيكتيد_نتيجة": "oso_cloud.types.ExpectedResult",
    "وسو_كلاود_ابي_API": "oso_cloud.api.API",
    "وسو_كلاود_ابي_API_امسح_بيانات": "oso_cloud.api.API.clear_data",
    "وسو_كلاود_ابي_API_بوست_اكتيونس": "oso_cloud.api.API.post_actions",
    "وسو_كلاود_ابي_API_بوست_اكتيونس_كويري": "oso_cloud.api.API.post_actions_query",
    "وسو_كلاود_ابي_API_بوست_اوثوريز": "oso_cloud.api.API.post_authorize",
    "وسو_كلاود_ابي_API_بوست_اوثوريز_كويري": "oso_cloud.api.API.post_authorize_query",
    "وسو_كلاود_ابي_API_بوست_باتش": "oso_cloud.api.API.post_batch",
    "وسو_كلاود_ابي_API_بوست_بوليسي": "oso_cloud.api.API.post_policy",
    "وسو_كلاود_ابي_API_بوست_قائمة": "oso_cloud.api.API.post_list",
    "وسو_كلاود_ابي_API_بوست_قائمة_كويري": "oso_cloud.api.API.post_list_query",
    "وسو_كلاود_ابي_API_بوست_كويري": "oso_cloud.api.API.post_query",
    "وسو_كلاود_ابي_API_بوست_كويري_لوكال": "oso_cloud.api.API.post_query_local",
    "وسو_كلاود_ابي_API_بوست_يكسبيكتيد_نتيجة": "oso_cloud.api.API.post_expected_result",
    "وسو_كلاود_ابي_API_جلب_بوليسي": "oso_cloud.api.API.get_policy",
    "وسو_كلاود_ابي_API_جلب_بوليسي_ميتاداتا": "oso_cloud.api.API.get_policy_metadata",
    "وسو_كلاود_ابي_API_جلب_فاكتس": "oso_cloud.api.API.get_facts",
    "وسو_كلاود_ابي_ابي_نتيجة": "oso_cloud.api.ApiResult",
    "وسو_كلاود_ابي_اكتيونس_كويري": "oso_cloud.api.ActionsQuery",
    "وسو_كلاود_ابي_اكتيونس_نتيجة": "oso_cloud.api.ActionsResult",
    "وسو_كلاود_ابي_اوثوريز_كويري": "oso_cloud.api.AuthorizeQuery",
    "وسو_كلاود_ابي_اوثوريز_نتيجة": "oso_cloud.api.AuthorizeResult",
    "وسو_كلاود_ابي_باتش_ديليتيس": "oso_cloud.api.BatchDeletes",
    "وسو_كلاود_ابي_باتش_ينسيرتس": "oso_cloud.api.BatchInserts",
    "وسو_كلاود_ابي_بوليسي": "oso_cloud.api.Policy",
    "وسو_كلاود_ابي_بوليسي_ميتاداتا": "oso_cloud.api.PolicyMetadata",
    "وسو_كلاود_ابي_جلب_بوليسي_نتيجة": "oso_cloud.api.GetPolicyResult",
    "وسو_كلاود_ابي_ريساورك_ميتاداتا": "oso_cloud.api.ResourceMetadata",
    "وسو_كلاود_ابي_فاريابل_فاكت": "oso_cloud.api.VariableFact",
    "وسو_كلاود_ابي_فاريابل_فاكت_فروم_جسون": "oso_cloud.api.VariableFact.from_json",
    "وسو_كلاود_ابي_فاريابل_قيمة": "oso_cloud.api.VariableValue",
    "وسو_كلاود_ابي_قائمة_كويري": "oso_cloud.api.ListQuery",
    "وسو_كلاود_ابي_قائمة_نتيجة": "oso_cloud.api.ListResult",
    "وسو_كلاود_ابي_كونكريت_فاكت": "oso_cloud.api.ConcreteFact",
    "وسو_كلاود_ابي_كونكريت_فاكت_فروم_جسون": "oso_cloud.api.ConcreteFact.from_json",
    "وسو_كلاود_ابي_كونكريت_قيمة": "oso_cloud.api.ConcreteValue",
    "وسو_كلاود_ابي_كويري_نتيجة": "oso_cloud.api.QueryResult",
    "وسو_كلاود_ابي_لوكال_كويري_سيليكت": "oso_cloud.api.LocalQuerySelect",
    "وسو_كلاود_ابي_لوكال_كويري_صفّي": "oso_cloud.api.LocalQueryFilter",
    "وسو_كلاود_ابي_لوكال_كويري_نتيجة": "oso_cloud.api.LocalQueryResult",
    "وسو_كلاود_ابي_وسو_استثناء": "oso_cloud.api.OsoException",
    "وسو_كلاود_باريتي_هاندل_باريتي_هاندل": "oso_cloud.parity_handle.ParityHandle",
    "وسو_كلاود_باريتي_هاندل_باريتي_هاندل_يكسبيكت": "oso_cloud.parity_handle.ParityHandle.expect",
    "وسو_كلاود_فور_اجينتس_تول_استدعاء_خطأ": "oso_cloud.for_agents.ToolCallError",
    "وسو_كلاود_فور_اجينتس_تول_استدعاء_ريسبونس": "oso_cloud.for_agents.ToolCallResponse",
    "وسو_كلاود_فور_اجينتس_تول_استدعاء_ريكويست": "oso_cloud.for_agents.ToolCallRequest",
    "وسو_كلاود_فور_اجينتس_فور_اجينتس": "oso_cloud.for_agents.ForAgents",
    "وسو_كلاود_فور_اجينتس_فور_اجينتس_تول_استدعاء_خطأ": "oso_cloud.for_agents.ForAgents.tool_call_error",
    "وسو_كلاود_فور_اجينتس_فور_اجينتس_تول_استدعاء_ريسبونس": "oso_cloud.for_agents.ForAgents.tool_call_response",
    "وسو_كلاود_فور_اجينتس_فور_اجينتس_تول_استدعاء_ريكويست": "oso_cloud.for_agents.ForAgents.tool_call_request",
    "وسو_كلاود_فور_اجينتس_فور_اجينتس_ميساج_إلى_وسير": "oso_cloud.for_agents.ForAgents.message_to_user",
    "وسو_كلاود_فور_اجينتس_فور_اجينتس_ميساج_فروم_وسير": "oso_cloud.for_agents.ForAgents.message_from_user",
    "وسو_كلاود_فور_اجينتس_ميساج_إلى_وسير": "oso_cloud.for_agents.MessageToUser",
    "وسو_كلاود_فور_اجينتس_ميساج_فروم_وسير": "oso_cloud.for_agents.MessageFromUser",
    "وسو_كلاود_فور_اجينتس_يفينت_أساس": "oso_cloud.for_agents.EventBase",
    "وسو_كلاود_كويري_ابي_كويري_استدعاء": "oso_cloud.query.ApiQueryCall",
    "وسو_كلاود_كويري_تيبيد_فار": "oso_cloud.query.typed_var",
    "وسو_كلاود_كويري_كويري_بويلدير": "oso_cloud.query.QueryBuilder",
    "وسو_كلاود_كويري_كويري_بويلدير_اند": "oso_cloud.query.QueryBuilder.and_",
    "وسو_كلاود_كويري_كويري_بويلدير_كلون": "oso_cloud.query.QueryBuilder.clone",
    "وسو_كلاود_كويري_كويري_بويلدير_ويث_كونتيكست_فاكتس": "oso_cloud.query.QueryBuilder.with_context_facts",
    "وسو_كلاود_كويري_كويري_بويلدير_يفالوات": "oso_cloud.query.QueryBuilder.evaluate",
    "وسو_كلاود_كويري_كويري_بويلدير_يفالوات_لوكال_سيليكت": "oso_cloud.query.QueryBuilder.evaluate_local_select",
    "وسو_كلاود_كويري_كويري_بويلدير_يفالوات_لوكال_صفّي": "oso_cloud.query.QueryBuilder.evaluate_local_filter",
    "وسو_كلاود_كويري_كويري_بويلدير_ين": "oso_cloud.query.QueryBuilder.in_",
    "وسو_كلاود_كويري_كويري_بويلدير_ينيت": "oso_cloud.query.QueryBuilder.init",
    "وسو_كلاود_كويري_كويري_فاريابل": "oso_cloud.query.QueryVariable",
    "وسو_كلاود_كويري_كويري_كونسترينت": "oso_cloud.query.QueryConstraint",
    "وسو_كلاود_كويري_كويري_كونسترينت_كلون": "oso_cloud.query.QueryConstraint.clone",
    "وسو_كلاود_هيلبيرس_إلى_ابي_فاريابل_فاكت": "oso_cloud.helpers.to_api_variable_fact",
    "وسو_كلاود_هيلبيرس_إلى_ابي_فاريابل_قيمة": "oso_cloud.helpers.to_api_variable_value",
    "وسو_كلاود_هيلبيرس_إلى_ابي_فاكت": "oso_cloud.helpers.to_api_fact",
    "وسو_كلاود_هيلبيرس_إلى_ابي_فاكتس": "oso_cloud.helpers.to_api_facts",
    "وسو_كلاود_هيلبيرس_إلى_ابي_قيمة": "oso_cloud.helpers.to_api_value",
    "وسو_كلاود_هيلبيرس_فروم_ابي_فاكت": "oso_cloud.helpers.from_api_fact",
    "وسو_كلاود_هيلبيرس_فروم_ابي_فاكتس": "oso_cloud.helpers.from_api_facts",
    "وسو_كلاود_هيلبيرس_فروم_ابي_كونكريت_قيمة": "oso_cloud.helpers.from_api_concrete_value",
    "وسو_كلاود_هيلبيرس_كونفيرت_إلى_نص": "oso_cloud.helpers.convert_to_str",
    "وسو_كلاود_وسو_باتش_ترانساكتيون": "oso_cloud.oso.BatchTransaction",
    "وسو_كلاود_وسو_باتش_ترانساكتيون_أدرج": "oso_cloud.oso.BatchTransaction.insert",
    "وسو_كلاود_وسو_باتش_ترانساكتيون_احذف": "oso_cloud.oso.BatchTransaction.delete",
    "وسو_كلاود_وسو_وسو": "oso_cloud.oso.Oso",
    "وسو_كلاود_وسو_وسو_أدرج": "oso_cloud.oso.Oso.insert",
    "وسو_كلاود_وسو_وسو_احذف": "oso_cloud.oso.Oso.delete",
    "وسو_كلاود_وسو_وسو_اكتيونس": "oso_cloud.oso.Oso.actions",
    "وسو_كلاود_وسو_وسو_اكتيونس_لوكال": "oso_cloud.oso.Oso.actions_local",
    "وسو_كلاود_وسو_وسو_اوثوريز": "oso_cloud.oso.Oso.authorize",
    "وسو_كلاود_وسو_وسو_اوثوريز_لوكال": "oso_cloud.oso.Oso.authorize_local",
    "وسو_كلاود_وسو_وسو_باتش": "oso_cloud.oso.Oso.batch",
    "وسو_كلاود_وسو_وسو_بوليسي": "oso_cloud.oso.Oso.policy",
    "وسو_كلاود_وسو_وسو_بويلد_كويري": "oso_cloud.oso.Oso.build_query",
    "وسو_كلاود_وسو_وسو_جلب": "oso_cloud.oso.Oso.get",
    "وسو_كلاود_وسو_وسو_جلب_بوليسي_ميتاداتا": "oso_cloud.oso.Oso.get_policy_metadata",
    "وسو_كلاود_وسو_وسو_فور_اجينتس": "oso_cloud.oso.Oso.for_agents",
    "وسو_كلاود_وسو_وسو_قائمة": "oso_cloud.oso.Oso.list",
    "وسو_كلاود_وسو_وسو_قائمة_باجيناتيد": "oso_cloud.oso.Oso.list_paginated",
    "وسو_كلاود_وسو_وسو_قائمة_لوكال": "oso_cloud.oso.Oso.list_local",
}

OSO_CLOUD_CONSTS = {
    "وسو_كلاود_ابي_HTTP_ERROR_MAX_TIME": "oso_cloud.api.HTTP_ERROR_MAX_TIME",
    "وسو_كلاود_ابي_HTTP_ERROR_MAX_ريتريس": "oso_cloud.api.HTTP_ERROR_MAX_RETRIES",
    "وسو_كلاود_ابي_نيتورك_ERROR_MAX_TIME": "oso_cloud.api.NETWORK_ERROR_MAX_TIME",
    "وسو_كلاود_ابي_نيتورك_ERROR_MAX_ريتريس": "oso_cloud.api.NETWORK_ERROR_MAX_RETRIES",
    "وسو_كلاود_كويري_TYPE_تشيكينج": "oso_cloud.query.TYPE_CHECKING",
}

IMPORT_MODULES = ['oso_cloud', 'oso_cloud.api', 'oso_cloud.for_agents', 'oso_cloud.helpers', 'oso_cloud.oso', 'oso_cloud.parity_handle', 'oso_cloud.query', 'oso_cloud.types']
IMPORT_CHECK = r"(?<![\w.])(?:oso_cloud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSO_CLOUD_HELP = [
    "# oso_cloud - مكتبة oso_cloud للغة APL",
]

_OSO_CLOUD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oso_cloud_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSO_CLOUD_CONSTS:
        return OSO_CLOUD_CONSTS[word]
    if word in OSO_CLOUD_FUNCS:
        return OSO_CLOUD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSO_CLOUD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSO_CLOUD_TOKEN.sub(_oso_cloud_replace, text)
