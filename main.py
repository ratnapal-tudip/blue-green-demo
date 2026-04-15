# Source - https://stackoverflow.com/a/65917164
# Posted by do-me, modified by community. See post 'Timeline' for change history
# Retrieved 2026-04-15, License - CC BY-SA 4.0

from fastapi import FastAPI
from starlette.responses import FileResponse

app = FastAPI()

@app.get('/')
async def home():
    return FileResponse("index.html")

