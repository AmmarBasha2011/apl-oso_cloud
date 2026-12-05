# مكتبة oso_cloud للغة APL

مكتبة oso_cloud للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oso_cloud`.

## التثبيت

```
عمار مكتبة تحميل oso_cloud
```

أو من داخل مشروعك:

```apl
استورد oso_cloud
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oso_cloud`، فلازم تكون متسطبة:

```
pip install oso-cloud
```

## الكلمات اللي بتضيفها

**104 عنصراً عربياً** (الدوال: 99، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسو_كلاود_أنواع_قيمة` | `oso_cloud.types.Value` | دالة |
| `وسو_كلاود_أنواع_قيمة_من_نوع` | `oso_cloud.types.ValueOfType` | دالة |
| `وسو_كلاود_أنواع_يكسبيكتيد_نتيجة` | `oso_cloud.types.ExpectedResult` | دالة |
| `وسو_كلاود_ابي_API` | `oso_cloud.api.API` | دالة |
| `وسو_كلاود_ابي_API_امسح_بيانات` | `oso_cloud.api.API.clear_data` | دالة |
| `وسو_كلاود_ابي_API_بوست_اكتيونس` | `oso_cloud.api.API.post_actions` | دالة |
| `وسو_كلاود_ابي_API_بوست_اكتيونس_كويري` | `oso_cloud.api.API.post_actions_query` | دالة |
| `وسو_كلاود_ابي_API_بوست_اوثوريز` | `oso_cloud.api.API.post_authorize` | دالة |
| `وسو_كلاود_ابي_API_بوست_اوثوريز_كويري` | `oso_cloud.api.API.post_authorize_query` | دالة |
| `وسو_كلاود_ابي_API_بوست_باتش` | `oso_cloud.api.API.post_batch` | دالة |
| `وسو_كلاود_ابي_API_بوست_بوليسي` | `oso_cloud.api.API.post_policy` | دالة |
| `وسو_كلاود_ابي_API_بوست_قائمة` | `oso_cloud.api.API.post_list` | دالة |
| `وسو_كلاود_ابي_API_بوست_قائمة_كويري` | `oso_cloud.api.API.post_list_query` | دالة |
| `وسو_كلاود_ابي_API_بوست_كويري` | `oso_cloud.api.API.post_query` | دالة |
| `وسو_كلاود_ابي_API_بوست_كويري_لوكال` | `oso_cloud.api.API.post_query_local` | دالة |
| `وسو_كلاود_ابي_API_بوست_يكسبيكتيد_نتيجة` | `oso_cloud.api.API.post_expected_result` | دالة |
| `وسو_كلاود_ابي_API_جلب_بوليسي` | `oso_cloud.api.API.get_policy` | دالة |
| `وسو_كلاود_ابي_API_جلب_بوليسي_ميتاداتا` | `oso_cloud.api.API.get_policy_metadata` | دالة |
| `وسو_كلاود_ابي_API_جلب_فاكتس` | `oso_cloud.api.API.get_facts` | دالة |
| `وسو_كلاود_ابي_ابي_نتيجة` | `oso_cloud.api.ApiResult` | دالة |
| `وسو_كلاود_ابي_اكتيونس_كويري` | `oso_cloud.api.ActionsQuery` | دالة |
| `وسو_كلاود_ابي_اكتيونس_نتيجة` | `oso_cloud.api.ActionsResult` | دالة |
| `وسو_كلاود_ابي_اوثوريز_كويري` | `oso_cloud.api.AuthorizeQuery` | دالة |
| `وسو_كلاود_ابي_اوثوريز_نتيجة` | `oso_cloud.api.AuthorizeResult` | دالة |
| `وسو_كلاود_ابي_باتش_ديليتيس` | `oso_cloud.api.BatchDeletes` | دالة |
| `وسو_كلاود_ابي_باتش_ينسيرتس` | `oso_cloud.api.BatchInserts` | دالة |
| `وسو_كلاود_ابي_بوليسي` | `oso_cloud.api.Policy` | دالة |
| `وسو_كلاود_ابي_بوليسي_ميتاداتا` | `oso_cloud.api.PolicyMetadata` | دالة |
| `وسو_كلاود_ابي_جلب_بوليسي_نتيجة` | `oso_cloud.api.GetPolicyResult` | دالة |
| `وسو_كلاود_ابي_ريساورك_ميتاداتا` | `oso_cloud.api.ResourceMetadata` | دالة |
| `وسو_كلاود_ابي_فاريابل_فاكت` | `oso_cloud.api.VariableFact` | دالة |
| `وسو_كلاود_ابي_فاريابل_فاكت_فروم_جسون` | `oso_cloud.api.VariableFact.from_json` | دالة |
| `وسو_كلاود_ابي_فاريابل_قيمة` | `oso_cloud.api.VariableValue` | دالة |
| `وسو_كلاود_ابي_قائمة_كويري` | `oso_cloud.api.ListQuery` | دالة |
| `وسو_كلاود_ابي_قائمة_نتيجة` | `oso_cloud.api.ListResult` | دالة |
| `وسو_كلاود_ابي_كونكريت_فاكت` | `oso_cloud.api.ConcreteFact` | دالة |
| `وسو_كلاود_ابي_كونكريت_فاكت_فروم_جسون` | `oso_cloud.api.ConcreteFact.from_json` | دالة |
| `وسو_كلاود_ابي_كونكريت_قيمة` | `oso_cloud.api.ConcreteValue` | دالة |
| `وسو_كلاود_ابي_كويري_نتيجة` | `oso_cloud.api.QueryResult` | دالة |
| `وسو_كلاود_ابي_لوكال_كويري_سيليكت` | `oso_cloud.api.LocalQuerySelect` | دالة |
| `وسو_كلاود_ابي_لوكال_كويري_صفّي` | `oso_cloud.api.LocalQueryFilter` | دالة |
| `وسو_كلاود_ابي_لوكال_كويري_نتيجة` | `oso_cloud.api.LocalQueryResult` | دالة |
| `وسو_كلاود_ابي_وسو_استثناء` | `oso_cloud.api.OsoException` | دالة |
| `وسو_كلاود_باريتي_هاندل_باريتي_هاندل` | `oso_cloud.parity_handle.ParityHandle` | دالة |
| `وسو_كلاود_باريتي_هاندل_باريتي_هاندل_يكسبيكت` | `oso_cloud.parity_handle.ParityHandle.expect` | دالة |
| `وسو_كلاود_فور_اجينتس_تول_استدعاء_خطأ` | `oso_cloud.for_agents.ToolCallError` | دالة |
| `وسو_كلاود_فور_اجينتس_تول_استدعاء_ريسبونس` | `oso_cloud.for_agents.ToolCallResponse` | دالة |
| `وسو_كلاود_فور_اجينتس_تول_استدعاء_ريكويست` | `oso_cloud.for_agents.ToolCallRequest` | دالة |
| `وسو_كلاود_فور_اجينتس_فور_اجينتس` | `oso_cloud.for_agents.ForAgents` | دالة |
| `وسو_كلاود_فور_اجينتس_فور_اجينتس_تول_استدعاء_خطأ` | `oso_cloud.for_agents.ForAgents.tool_call_error` | دالة |
| `وسو_كلاود_فور_اجينتس_فور_اجينتس_تول_استدعاء_ريسبونس` | `oso_cloud.for_agents.ForAgents.tool_call_response` | دالة |
| `وسو_كلاود_فور_اجينتس_فور_اجينتس_تول_استدعاء_ريكويست` | `oso_cloud.for_agents.ForAgents.tool_call_request` | دالة |
| `وسو_كلاود_فور_اجينتس_فور_اجينتس_ميساج_إلى_وسير` | `oso_cloud.for_agents.ForAgents.message_to_user` | دالة |
| `وسو_كلاود_فور_اجينتس_فور_اجينتس_ميساج_فروم_وسير` | `oso_cloud.for_agents.ForAgents.message_from_user` | دالة |
| `وسو_كلاود_فور_اجينتس_ميساج_إلى_وسير` | `oso_cloud.for_agents.MessageToUser` | دالة |
| `وسو_كلاود_فور_اجينتس_ميساج_فروم_وسير` | `oso_cloud.for_agents.MessageFromUser` | دالة |
| `وسو_كلاود_فور_اجينتس_يفينت_أساس` | `oso_cloud.for_agents.EventBase` | دالة |
| `وسو_كلاود_كويري_ابي_كويري_استدعاء` | `oso_cloud.query.ApiQueryCall` | دالة |
| `وسو_كلاود_كويري_تيبيد_فار` | `oso_cloud.query.typed_var` | دالة |
| `وسو_كلاود_كويري_كويري_بويلدير` | `oso_cloud.query.QueryBuilder` | دالة |
| `وسو_كلاود_كويري_كويري_بويلدير_اند` | `oso_cloud.query.QueryBuilder.and_` | دالة |
| `وسو_كلاود_كويري_كويري_بويلدير_كلون` | `oso_cloud.query.QueryBuilder.clone` | دالة |
| `وسو_كلاود_كويري_كويري_بويلدير_ويث_كونتيكست_فاكتس` | `oso_cloud.query.QueryBuilder.with_context_facts` | دالة |
| `وسو_كلاود_كويري_كويري_بويلدير_يفالوات` | `oso_cloud.query.QueryBuilder.evaluate` | دالة |
| `وسو_كلاود_كويري_كويري_بويلدير_يفالوات_لوكال_سيليكت` | `oso_cloud.query.QueryBuilder.evaluate_local_select` | دالة |
| `وسو_كلاود_كويري_كويري_بويلدير_يفالوات_لوكال_صفّي` | `oso_cloud.query.QueryBuilder.evaluate_local_filter` | دالة |
| `وسو_كلاود_كويري_كويري_بويلدير_ين` | `oso_cloud.query.QueryBuilder.in_` | دالة |
| `وسو_كلاود_كويري_كويري_بويلدير_ينيت` | `oso_cloud.query.QueryBuilder.init` | دالة |
| `وسو_كلاود_كويري_كويري_فاريابل` | `oso_cloud.query.QueryVariable` | دالة |
| `وسو_كلاود_كويري_كويري_كونسترينت` | `oso_cloud.query.QueryConstraint` | دالة |
| `وسو_كلاود_كويري_كويري_كونسترينت_كلون` | `oso_cloud.query.QueryConstraint.clone` | دالة |
| `وسو_كلاود_هيلبيرس_إلى_ابي_فاريابل_فاكت` | `oso_cloud.helpers.to_api_variable_fact` | دالة |
| `وسو_كلاود_هيلبيرس_إلى_ابي_فاريابل_قيمة` | `oso_cloud.helpers.to_api_variable_value` | دالة |
| `وسو_كلاود_هيلبيرس_إلى_ابي_فاكت` | `oso_cloud.helpers.to_api_fact` | دالة |
| `وسو_كلاود_هيلبيرس_إلى_ابي_فاكتس` | `oso_cloud.helpers.to_api_facts` | دالة |
| `وسو_كلاود_هيلبيرس_إلى_ابي_قيمة` | `oso_cloud.helpers.to_api_value` | دالة |
| `وسو_كلاود_هيلبيرس_فروم_ابي_فاكت` | `oso_cloud.helpers.from_api_fact` | دالة |
| `وسو_كلاود_هيلبيرس_فروم_ابي_فاكتس` | `oso_cloud.helpers.from_api_facts` | دالة |
| `وسو_كلاود_هيلبيرس_فروم_ابي_كونكريت_قيمة` | `oso_cloud.helpers.from_api_concrete_value` | دالة |
| `وسو_كلاود_هيلبيرس_كونفيرت_إلى_نص` | `oso_cloud.helpers.convert_to_str` | دالة |
| `وسو_كلاود_وسو_باتش_ترانساكتيون` | `oso_cloud.oso.BatchTransaction` | دالة |
| `وسو_كلاود_وسو_باتش_ترانساكتيون_أدرج` | `oso_cloud.oso.BatchTransaction.insert` | دالة |
| `وسو_كلاود_وسو_باتش_ترانساكتيون_احذف` | `oso_cloud.oso.BatchTransaction.delete` | دالة |
| `وسو_كلاود_وسو_وسو` | `oso_cloud.oso.Oso` | دالة |
| `وسو_كلاود_وسو_وسو_أدرج` | `oso_cloud.oso.Oso.insert` | دالة |
| `وسو_كلاود_وسو_وسو_احذف` | `oso_cloud.oso.Oso.delete` | دالة |
| `وسو_كلاود_وسو_وسو_اكتيونس` | `oso_cloud.oso.Oso.actions` | دالة |
| `وسو_كلاود_وسو_وسو_اكتيونس_لوكال` | `oso_cloud.oso.Oso.actions_local` | دالة |
| `وسو_كلاود_وسو_وسو_اوثوريز` | `oso_cloud.oso.Oso.authorize` | دالة |
| `وسو_كلاود_وسو_وسو_اوثوريز_لوكال` | `oso_cloud.oso.Oso.authorize_local` | دالة |
| `وسو_كلاود_وسو_وسو_باتش` | `oso_cloud.oso.Oso.batch` | دالة |
| `وسو_كلاود_وسو_وسو_بوليسي` | `oso_cloud.oso.Oso.policy` | دالة |
| `وسو_كلاود_وسو_وسو_بويلد_كويري` | `oso_cloud.oso.Oso.build_query` | دالة |
| `وسو_كلاود_وسو_وسو_جلب` | `oso_cloud.oso.Oso.get` | دالة |
| `وسو_كلاود_وسو_وسو_جلب_بوليسي_ميتاداتا` | `oso_cloud.oso.Oso.get_policy_metadata` | دالة |
| `وسو_كلاود_وسو_وسو_فور_اجينتس` | `oso_cloud.oso.Oso.for_agents` | دالة |
| `وسو_كلاود_وسو_وسو_قائمة` | `oso_cloud.oso.Oso.list` | دالة |
| `وسو_كلاود_وسو_وسو_قائمة_باجيناتيد` | `oso_cloud.oso.Oso.list_paginated` | دالة |
| `وسو_كلاود_وسو_وسو_قائمة_لوكال` | `oso_cloud.oso.Oso.list_local` | دالة |
| `وسو_كلاود_ابي_HTTP_ERROR_MAX_TIME` | `oso_cloud.api.HTTP_ERROR_MAX_TIME` | ثابت |
| `وسو_كلاود_ابي_HTTP_ERROR_MAX_ريتريس` | `oso_cloud.api.HTTP_ERROR_MAX_RETRIES` | ثابت |
| `وسو_كلاود_ابي_نيتورك_ERROR_MAX_TIME` | `oso_cloud.api.NETWORK_ERROR_MAX_TIME` | ثابت |
| `وسو_كلاود_ابي_نيتورك_ERROR_MAX_ريتريس` | `oso_cloud.api.NETWORK_ERROR_MAX_RETRIES` | ثابت |
| `وسو_كلاود_كويري_TYPE_تشيكينج` | `oso_cloud.query.TYPE_CHECKING` | ثابت |
