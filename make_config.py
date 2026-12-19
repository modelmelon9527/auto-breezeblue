import json, os
from pathlib import Path

acct = {
    "id": "gh",
    "name": os.environ.get("BB_NAME") or "主号",
    "email": os.environ["BB_EMAIL"].strip(),
    "password": os.environ["BB_PASSWORD"],
    "cookie": "",
    "enabled": True,
    "reward_tier": "",
    "added_at": "",
    "last_result": None,
}
Path("config.json").write_text(
    json.dumps({"version": 2, "accounts": [acct]}, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
print("config.json ready for", acct["email"])
