Last updated: 2026-12-08

# مكتبة delta_cas للغة APL

مكتبة delta_cas للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `delta_cas`.

## التثبيت

```
عمار مكتبة تحميل delta_cas
```

أو من داخل مشروعك:

```apl
استورد delta_cas
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `delta_cas`، فلازم تكون متسطبة:

```
pip install delta-cas
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 51، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فرق_كاس_اجينت_اجينت` | `delta_cas.agent.Agent` | دالة |
| `فرق_كاس_اجينت_اجينت_ديسكريب_جول` | `delta_cas.agent.Agent.describe_goal` | دالة |
| `فرق_كاس_اجينت_اجينت_ريستور_وال_إلى_ستور` | `delta_cas.agent.Agent.restore_wal_to_store` | دالة |
| `فرق_كاس_اجينت_اجينت_شغّل` | `delta_cas.agent.Agent.run` | دالة |
| `فرق_كاس_اجينت_اجينت_كومبوت_تشانجيس` | `delta_cas.agent.Agent.compute_changes` | دالة |
| `فرق_كاس_اجينت_اجينت_ونكوميتيد_وال` | `delta_cas.agent.Agent.uncommitted_wal` | دالة |
| `فرق_كاس_اكتيون_اكتيون_اوار_ميكسين` | `delta_cas.action.ActionAwareMixin` | دالة |
| `فرق_كاس_اكتيون_اكتيون_اوار_ميكسين_تشيك_اكتيون_كونفليكت` | `delta_cas.action.ActionAwareMixin.check_action_conflict` | دالة |
| `فرق_كاس_اكتيون_اكتيون_تشانجيس` | `delta_cas.action.action_changes` | دالة |
| `فرق_كاس_اكتيون_جد_دوبليكات_اكتيون` | `delta_cas.action.find_duplicate_action` | دالة |
| `فرق_كاس_اكتيون_قائمة_اكتيونس` | `delta_cas.action.list_actions` | دالة |
| `فرق_كاس_اكتيون_ماك_اكتيون_يد` | `delta_cas.action.make_action_id` | دالة |
| `فرق_كاس_اكتيون_هل_اكتيون_تيميد_اوت` | `delta_cas.action.is_action_timed_out` | دالة |
| `فرق_كاس_اكتيون_هل_كليم_منتهي` | `delta_cas.action.is_claim_expired` | دالة |
| `فرق_كاس_اكتيون_يكسيكوتور` | `delta_cas.action.Executor` | دالة |
| `فرق_كاس_اكتيون_يكسيكوتور_سويب_تيميد_اوت` | `delta_cas.action.Executor.sweep_timed_out` | دالة |
| `فرق_كاس_اكتيون_يكسيكوتور_سويب_منتهي_كليمس` | `delta_cas.action.Executor.sweep_expired_claims` | دالة |
| `فرق_كاس_اكتيون_يكسيكوتور_شغّل_بيندينج` | `delta_cas.action.Executor.run_pending` | دالة |
| `فرق_كاس_اكتيون_يكسيكوتور_يكسيكوت` | `delta_cas.action.Executor.execute` | دالة |
| `فرق_كاس_ستوراج_اتوميك_اكتب_جسون` | `delta_cas.storage.atomic_write_json` | دالة |
| `فرق_كاس_ستوراج_اقرأ_جسون` | `delta_cas.storage.read_json` | دالة |
| `فرق_كاس_ستوراج_سنابشوت_مسار` | `delta_cas.storage.snapshot_path` | دالة |
| `فرق_كاس_ستوراج_فرق_مسار` | `delta_cas.storage.delta_path` | دالة |
| `فرق_كاس_ستوراج_قفل_مسار` | `delta_cas.storage.lock_path` | دالة |
| `فرق_كاس_ستوراج_لوكال_اجينت_دير` | `delta_cas.storage.local_agent_dir` | دالة |
| `فرق_كاس_ستوراج_لوكال_فرق_مسار` | `delta_cas.storage.local_delta_path` | دالة |
| `فرق_كاس_ستوراج_ملف_قفل` | `delta_cas.storage.FileLock` | دالة |
| `فرق_كاس_ستوراج_ميتا_مسار` | `delta_cas.storage.meta_path` | دالة |
| `فرق_كاس_ستوراج_ينسور_ديرس` | `delta_cas.storage.ensure_dirs` | دالة |
| `فرق_كاس_كور_ستور` | `delta_cas.core.Store` | دالة |
| `فرق_كاس_كور_ستور_اقرأ` | `delta_cas.core.Store.read` | دالة |
| `فرق_كاس_كور_ستور_اقرأ_عند` | `delta_cas.core.Store.read_at` | دالة |
| `فرق_كاس_كور_ستور_اكتب` | `delta_cas.core.Store.write` | دالة |
| `فرق_كاس_كور_ستور_ريكوفير` | `delta_cas.core.Store.recover` | دالة |
| `فرق_كاس_كور_ستور_كومباكت_نو` | `delta_cas.core.Store.compact_now` | دالة |
| `فرق_كاس_كور_ستور_هيستوري` | `delta_cas.core.Store.history` | دالة |
| `فرق_كاس_كور_ستور_ينيت` | `delta_cas.core.Store.init` | دالة |
| `فرق_كاس_كور_سنابشوت` | `delta_cas.core.Snapshot` | دالة |
| `فرق_كاس_كور_سنابشوت_إلى_قاموس` | `delta_cas.core.Snapshot.to_dict` | دالة |
| `فرق_كاس_كور_سنابشوت_فروم_قاموس` | `delta_cas.core.Snapshot.from_dict` | دالة |
| `فرق_كاس_كور_فرق` | `delta_cas.core.Delta` | دالة |
| `فرق_كاس_كور_فرق_إلى_قاموس` | `delta_cas.core.Delta.to_dict` | دالة |
| `فرق_كاس_كور_فرق_فروم_قاموس` | `delta_cas.core.Delta.from_dict` | دالة |
| `فرق_كاس_كور_فرق_فيريفي_تشيكسوم` | `delta_cas.core.Delta.verify_checksum` | دالة |
| `فرق_كاس_يبوتش_يبوتش_كورديناتور` | `delta_cas.epoch.EpochCoordinator` | دالة |
| `فرق_كاس_يبوتش_يبوتش_كورديناتور_انتظار` | `delta_cas.epoch.EpochCoordinator.wait` | دالة |
| `فرق_كاس_يبوتش_يبوتش_كورديناتور_تشيك` | `delta_cas.epoch.EpochCoordinator.check` | دالة |
| `فرق_كاس_ينتينت_انثروبيك_ينتينت_فن` | `delta_cas.intent.anthropic_intent_fn` | دالة |
| `فرق_كاس_ينتينت_نوب_ينتينت_فن` | `delta_cas.intent.noop_intent_fn` | دالة |
| `فرق_كاس_ينتينت_وبيني_ينتينت_فن` | `delta_cas.intent.openai_intent_fn` | دالة |
| `فرق_كاس_ينتينت_ينتينت_هل_فاليد` | `delta_cas.intent.intent_is_valid` | دالة |
| `فرق_كاس_اجينت_اجينت_MAX_ريتريس` | `delta_cas.agent.Agent.MAX_RETRIES` | ثابت |
| `فرق_كاس_اجينت_اجينت_RETRY_DELAY` | `delta_cas.agent.Agent.RETRY_DELAY` | ثابت |
| `فرق_كاس_اكتيون_افتراضي_CLAIM_TTL` | `delta_cas.action.DEFAULT_CLAIM_TTL` | ثابت |
| `فرق_كاس_اكتيون_افتراضي_ينتهي_ثوانٍ` | `delta_cas.action.DEFAULT_EXPIRES_SECONDS` | ثابت |
| `فرق_كاس_اكتيون_بيندينج` | `delta_cas.action.PENDING` | ثابت |
| `فرق_كاس_اكتيون_سوكسيس` | `delta_cas.action.SUCCESS` | ثابت |
| `فرق_كاس_اكتيون_فيليد` | `delta_cas.action.FAILED` | ثابت |
| `فرق_كاس_اكتيون_كليميد` | `delta_cas.action.CLAIMED` | ثابت |
| `فرق_كاس_بيندينج` | `delta_cas.PENDING` | ثابت |
| `فرق_كاس_سوكسيس` | `delta_cas.SUCCESS` | ثابت |
| `فرق_كاس_فيليد` | `delta_cas.FAILED` | ثابت |
| `فرق_كاس_كليميد` | `delta_cas.CLAIMED` | ثابت |
