import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "backend"
sys.path.insert(0, str(BACKEND))

from app.main import app as backend_app


class SkillioAPI:
    async def __call__(self, scope, receive, send):
        if scope["type"] in {"http", "websocket"}:
            scope = dict(scope)
            path = scope["path"]
            if path == "/api":
                scope["path"] = "/"
            elif path.startswith("/api/"):
                scope["path"] = path[len("/api"):]

            raw_path = scope.get("raw_path")
            if raw_path:
                raw_path = bytes(raw_path)
                if raw_path == b"/api":
                    scope["raw_path"] = b"/"
                elif raw_path.startswith(b"/api/"):
                    scope["raw_path"] = raw_path[len(b"/api"):]

        await backend_app(scope, receive, send)


app = SkillioAPI()
