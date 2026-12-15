import sys
import ast
import xml.etree.ElementTree as ET
from lupa import LuaRuntime

table = ET.parse(sys.argv[1])
rows = table.findall(".//CheatEntry")
assert len(rows) == 55 and len({r.findtext("ID") for r in rows}) == 55
assert "Onimir" in rows[0].findtext("Description")
lua = LuaRuntime()
source = table.findtext("LuaScript")
lua.compile(source)
ast.parse(source.split("[==[")[1].split("]==]")[0])
for row in rows:
    script = row.findtext("AssemblerScript")
    if script:
        lua.compile(
            script.replace("{$lua}", "")
            .replace("[ENABLE]", "")
            .replace("[DISABLE]", "")
        )
print("55 entries, Lua and Python parsed")
