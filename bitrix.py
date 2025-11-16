import requests
from datetime import datetime, timedelta
from config import BITRIX_WEBHOOK_URL, EXPIRED_LEAD_HOURS


class BitrixAPI:
    def __init__(self, url):
        self.url = url.rstrip("/")

    def _call(self, method, params=None):
        response = requests.post(f"{self.url}/{method}", json=params or {})
        data = response.json()
        if "error" in data:
            raise Exception(data["error_description"])
        return data.get("result")

    def get_expired_leads(self):
        BITRIX_TZ_SHIFT = 3

        cutoff = datetime.utcnow() + timedelta(hours=BITRIX_TZ_SHIFT) - timedelta(hours=EXPIRED_LEAD_HOURS)
        cutoff_iso = cutoff.strftime("%Y-%m-%d %H:%M:%S")

        params = {
            "filter": {
                "STATUS_ID": "NEW",
                "<DATE_CREATE": cutoff_iso,
            },
            "select": ["ID", "TITLE", "PHONE", "NAME", "DATE_CREATE"],
        }

        return self._call("crm.lead.list", params)

    def add_comment(self, lead_id: int, text: str):
        return self._call("crm.timeline.comment.add", {
            "fields": {
                "ENTITY_TYPE_ID": 1,
                "ENTITY_ID": lead_id,
                "COMMENT": text,
            }
        })

    def postpone_task(self, lead_id: int):
        deadline = datetime.utcnow() + timedelta(hours=2)
        deadline_iso = deadline.strftime("%Y-%m-%dT%H:%M:%S")

        return self._call("tasks.task.add", {
            "fields": {
                "TITLE": f"Follow-up lead {lead_id}",
                "DEADLINE": deadline_iso,
                "UF_CRM_TASK": [f"L_{lead_id}"],
                "RESPONSIBLE_ID": 1,  # <— set user ID here
            }
        })


bitrix = BitrixAPI(BITRIX_WEBHOOK_URL)
