import os
import psycopg
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("postgres-readonly")

@mcp.tool()
def read_query(sql: str) -> str:
    """Р’С‹РїРѕР»РЅСЏРµС‚ С‚РѕР»СЊРєРѕ SELECT-Р·Р°РїСЂРѕСЃ Рє СѓС‡РµР±РЅРѕР№ Р±Р°Р·Рµ РґР°РЅРЅС‹С…."""
    if not sql.strip().lower().startswith("select"):
        return "РћС€РёР±РєР°: СЂР°Р·СЂРµС€РµРЅС‹ С‚РѕР»СЊРєРѕ SELECT-Р·Р°РїСЂРѕСЃС‹ (СЂРµР¶РёРј С‚РѕР»СЊРєРѕ С‡С‚РµРЅРёРµ)."
    url = os.environ["DATABASE_URL"].replace("postgresql+psycopg://", "postgresql://")
    with psycopg.connect(url) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            cols = [d[0] for d in cur.description] if cur.description else []
            rows = cur.fetchall()
            return str([dict(zip(cols, r)) for r in rows])

if __name__ == "__main__":
    mcp.run()
