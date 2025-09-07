import sqlite3
from notion_client import Client

# --- CONFIG ---
NOTION_API_KEY = "secret_xxx"   # replace with integration token
DB_IDS = {
    "capabilities": "xxxxx",    # Notion DB ID for Capabilities
}
SQLITE_FILE = "genset.db"
SCHEMA_FILE = "schema.sql"

# --- INIT ---
notion = Client(auth=NOTION_API_KEY)
conn = sqlite3.connect(SQLITE_FILE)
cur = conn.cursor()

# Ensure schema is present
with open(SCHEMA_FILE) as f:
    cur.executescript(f.read())

# --- HELPERS ---
def get_text(prop):
    if "title" in prop and prop["title"]:
        return prop["title"][0]["text"]["content"]
    if "rich_text" in prop and prop["rich_text"]:
        return prop["rich_text"][0]["text"]["content"]
    return ""

# --- SYNC ---
def sync_capabilities():
    results = notion.databases.query(database_id=DB_IDS["capabilities"])
    for page in results["results"]:
        props = page["properties"]
        name = get_text(props["Name"])
        description = get_text(props.get("Description", {}))
        owner = props.get("Owner", {}).get("people", [{}])[0].get("name", "")
        maturity = props.get("Maturity", {}).get("select", {}).get("name", "")
        cur.execute("""
            INSERT OR REPLACE INTO business_capabilities (id, name, description, owner, maturity)
            VALUES (?, ?, ?, ?, ?)
        """, (page["id"], name, description, owner, maturity))
    conn.commit()

if __name__ == "__main__":
    print("Syncing Capabilities...")
    sync_capabilities()
    print("Done! Data available in genset.db.")
