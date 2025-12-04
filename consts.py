from apscheduler.triggers.cron import CronTrigger
import pytz

GANYU_COLORS = {"light": 0xB5C5D7, "dark": 0x505EA9}
SETTINGS_IMG_URL = "https://i.imgur.com/cOvCeqF.png"
PRIMO_IMG_URL = "https://i.imgur.com/6NhUURa.png"
PAIMON_MOE_URL_BASE = "https://paimon.moe"
PAIMON_MOE_EVENT_IMG_BASE = "https://paimon.moe/images/events"
# Subject to change (if paimon.moe updates its location)
TIMELINE_REGEX = "/_app/immutable/chunks/timeline-\\w+.js"

PRIMO_EMOJI = "<:primogem:935934046029115462>"
MORA_EMOJI = "<:mora:935934436594286652>"
AEP_EMOJI = "<:aep:1249814893897449492>"
ACHIEVEMENT_EMOJI = "<:achievement:1249814725454467081>"
ABYSS_EMOJI = "<:abyss:1249817258856026273>"

# Daily reward becomes available at 5 pm UTC
DAILY_REWARD_CRON_TRIGGER = CronTrigger(
    hour="17", timezone=pytz.UTC, jitter=3600  # anytime within that hour
)

DAILY_HSR_REWARD_CRON_TRIGGER = CronTrigger(
    hour="18", timezone=pytz.UTC, jitter=3600  # anytime within that hour
)

CODE_POLLER_CRON_TRIGGER = CronTrigger(
    hour="*/2", timezone=pytz.UTC, jitter=600  # 10 min jitter
)

ACTIVITY_FEED_CRON_TRIGGER = CronTrigger(minute="*/5", timezone=pytz.UTC)  # every 5 min
ACTIVITY_FEED_CLEANUP_TRIGGER = CronTrigger(hour="0", timezone=pytz.UTC)  # once a day
