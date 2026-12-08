"""مولّد تلقائياً — مكتبة delta_cas لـ APL.

مكتبة delta_cas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية delta_cas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DELTA_CAS_FUNCS = {
    "فرق_كاس_اجينت_اجينت": "delta_cas.agent.Agent",
    "فرق_كاس_اجينت_اجينت_ديسكريب_جول": "delta_cas.agent.Agent.describe_goal",
    "فرق_كاس_اجينت_اجينت_ريستور_وال_إلى_ستور": "delta_cas.agent.Agent.restore_wal_to_store",
    "فرق_كاس_اجينت_اجينت_شغّل": "delta_cas.agent.Agent.run",
    "فرق_كاس_اجينت_اجينت_كومبوت_تشانجيس": "delta_cas.agent.Agent.compute_changes",
    "فرق_كاس_اجينت_اجينت_ونكوميتيد_وال": "delta_cas.agent.Agent.uncommitted_wal",
    "فرق_كاس_اكتيون_اكتيون_اوار_ميكسين": "delta_cas.action.ActionAwareMixin",
    "فرق_كاس_اكتيون_اكتيون_اوار_ميكسين_تشيك_اكتيون_كونفليكت": "delta_cas.action.ActionAwareMixin.check_action_conflict",
    "فرق_كاس_اكتيون_اكتيون_تشانجيس": "delta_cas.action.action_changes",
    "فرق_كاس_اكتيون_جد_دوبليكات_اكتيون": "delta_cas.action.find_duplicate_action",
    "فرق_كاس_اكتيون_قائمة_اكتيونس": "delta_cas.action.list_actions",
    "فرق_كاس_اكتيون_ماك_اكتيون_يد": "delta_cas.action.make_action_id",
    "فرق_كاس_اكتيون_هل_اكتيون_تيميد_اوت": "delta_cas.action.is_action_timed_out",
    "فرق_كاس_اكتيون_هل_كليم_منتهي": "delta_cas.action.is_claim_expired",
    "فرق_كاس_اكتيون_يكسيكوتور": "delta_cas.action.Executor",
    "فرق_كاس_اكتيون_يكسيكوتور_سويب_تيميد_اوت": "delta_cas.action.Executor.sweep_timed_out",
    "فرق_كاس_اكتيون_يكسيكوتور_سويب_منتهي_كليمس": "delta_cas.action.Executor.sweep_expired_claims",
    "فرق_كاس_اكتيون_يكسيكوتور_شغّل_بيندينج": "delta_cas.action.Executor.run_pending",
    "فرق_كاس_اكتيون_يكسيكوتور_يكسيكوت": "delta_cas.action.Executor.execute",
    "فرق_كاس_ستوراج_اتوميك_اكتب_جسون": "delta_cas.storage.atomic_write_json",
    "فرق_كاس_ستوراج_اقرأ_جسون": "delta_cas.storage.read_json",
    "فرق_كاس_ستوراج_سنابشوت_مسار": "delta_cas.storage.snapshot_path",
    "فرق_كاس_ستوراج_فرق_مسار": "delta_cas.storage.delta_path",
    "فرق_كاس_ستوراج_قفل_مسار": "delta_cas.storage.lock_path",
    "فرق_كاس_ستوراج_لوكال_اجينت_دير": "delta_cas.storage.local_agent_dir",
    "فرق_كاس_ستوراج_لوكال_فرق_مسار": "delta_cas.storage.local_delta_path",
    "فرق_كاس_ستوراج_ملف_قفل": "delta_cas.storage.FileLock",
    "فرق_كاس_ستوراج_ميتا_مسار": "delta_cas.storage.meta_path",
    "فرق_كاس_ستوراج_ينسور_ديرس": "delta_cas.storage.ensure_dirs",
    "فرق_كاس_كور_ستور": "delta_cas.core.Store",
    "فرق_كاس_كور_ستور_اقرأ": "delta_cas.core.Store.read",
    "فرق_كاس_كور_ستور_اقرأ_عند": "delta_cas.core.Store.read_at",
    "فرق_كاس_كور_ستور_اكتب": "delta_cas.core.Store.write",
    "فرق_كاس_كور_ستور_ريكوفير": "delta_cas.core.Store.recover",
    "فرق_كاس_كور_ستور_كومباكت_نو": "delta_cas.core.Store.compact_now",
    "فرق_كاس_كور_ستور_هيستوري": "delta_cas.core.Store.history",
    "فرق_كاس_كور_ستور_ينيت": "delta_cas.core.Store.init",
    "فرق_كاس_كور_سنابشوت": "delta_cas.core.Snapshot",
    "فرق_كاس_كور_سنابشوت_إلى_قاموس": "delta_cas.core.Snapshot.to_dict",
    "فرق_كاس_كور_سنابشوت_فروم_قاموس": "delta_cas.core.Snapshot.from_dict",
    "فرق_كاس_كور_فرق": "delta_cas.core.Delta",
    "فرق_كاس_كور_فرق_إلى_قاموس": "delta_cas.core.Delta.to_dict",
    "فرق_كاس_كور_فرق_فروم_قاموس": "delta_cas.core.Delta.from_dict",
    "فرق_كاس_كور_فرق_فيريفي_تشيكسوم": "delta_cas.core.Delta.verify_checksum",
    "فرق_كاس_يبوتش_يبوتش_كورديناتور": "delta_cas.epoch.EpochCoordinator",
    "فرق_كاس_يبوتش_يبوتش_كورديناتور_انتظار": "delta_cas.epoch.EpochCoordinator.wait",
    "فرق_كاس_يبوتش_يبوتش_كورديناتور_تشيك": "delta_cas.epoch.EpochCoordinator.check",
    "فرق_كاس_ينتينت_انثروبيك_ينتينت_فن": "delta_cas.intent.anthropic_intent_fn",
    "فرق_كاس_ينتينت_نوب_ينتينت_فن": "delta_cas.intent.noop_intent_fn",
    "فرق_كاس_ينتينت_وبيني_ينتينت_فن": "delta_cas.intent.openai_intent_fn",
    "فرق_كاس_ينتينت_ينتينت_هل_فاليد": "delta_cas.intent.intent_is_valid",
}

DELTA_CAS_CONSTS = {
    "فرق_كاس_اجينت_اجينت_MAX_ريتريس": "delta_cas.agent.Agent.MAX_RETRIES",
    "فرق_كاس_اجينت_اجينت_RETRY_DELAY": "delta_cas.agent.Agent.RETRY_DELAY",
    "فرق_كاس_اكتيون_افتراضي_CLAIM_TTL": "delta_cas.action.DEFAULT_CLAIM_TTL",
    "فرق_كاس_اكتيون_افتراضي_ينتهي_ثوانٍ": "delta_cas.action.DEFAULT_EXPIRES_SECONDS",
    "فرق_كاس_اكتيون_بيندينج": "delta_cas.action.PENDING",
    "فرق_كاس_اكتيون_سوكسيس": "delta_cas.action.SUCCESS",
    "فرق_كاس_اكتيون_فيليد": "delta_cas.action.FAILED",
    "فرق_كاس_اكتيون_كليميد": "delta_cas.action.CLAIMED",
    "فرق_كاس_بيندينج": "delta_cas.PENDING",
    "فرق_كاس_سوكسيس": "delta_cas.SUCCESS",
    "فرق_كاس_فيليد": "delta_cas.FAILED",
    "فرق_كاس_كليميد": "delta_cas.CLAIMED",
}

IMPORT_MODULES = ['delta_cas', 'delta_cas.action', 'delta_cas.agent', 'delta_cas.core', 'delta_cas.epoch', 'delta_cas.intent', 'delta_cas.storage']
IMPORT_CHECK = r"(?<![\w.])(?:delta_cas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DELTA_CAS_HELP = [
    "# delta_cas - مكتبة delta_cas للغة APL",
]

_DELTA_CAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _delta_cas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DELTA_CAS_CONSTS:
        return DELTA_CAS_CONSTS[word]
    if word in DELTA_CAS_FUNCS:
        return DELTA_CAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DELTA_CAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DELTA_CAS_TOKEN.sub(_delta_cas_replace, text)
