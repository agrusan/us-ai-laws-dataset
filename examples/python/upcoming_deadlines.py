"""Print the next ten AI compliance dates from data/deadlines.json."""
import datetime
import json
import pathlib

data = json.loads((pathlib.Path(__file__).resolve().parents[2] / "data" / "deadlines.json").read_text("utf-8"))
today = datetime.date.today().isoformat()
for item in [x for x in data["items"] if x["date"] >= today][:10]:
    print(item["date"], item["jurisdiction"], "-", item["title"], item["url"])
