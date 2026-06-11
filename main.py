import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.requests import Request
from fastapi.responses import FileResponse
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import pymysql

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

UPLOAD_DIR = ROOT / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

app = FastAPI(title="校园流浪动物救助领养系统", version="2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(pymysql.MySQLError)
async def mysql_exception_handler(request: Request, exc: pymysql.MySQLError):
    return JSONResponse(
        status_code=503,
        content={
            "detail": "数据库连接或表结构不可用。请先运行 1_安装依赖.bat，再运行 2_初始化数据库.bat，输入本机 MySQL root 密码后重启系统。",
            "error": str(exc),
        },
    )

from app.api import (  # noqa: E402
    adopt_record,
    adoptions,
    feed,
    pet_health,
    pets,
    rescue_help,
    rescues,
    stats,
    upload,
    users,
    volunteers,
)

app.include_router(users.router, prefix="/api/users", tags=["用户管理"])
app.include_router(pets.router, prefix="/api/pets", tags=["宠物信息管理"])
app.include_router(pet_health.router, prefix="/api/pet_health", tags=["宠物健康档案"])
app.include_router(volunteers.router, prefix="/api/volunteers", tags=["志愿者认证"])
app.include_router(adoptions.router, prefix="/api/adoptions", tags=["领养申请"])
app.include_router(adopt_record.router, prefix="/api/adopt_records", tags=["领养记录与回访"])
app.include_router(rescue_help.router, prefix="/api/rescue_helps", tags=["救助求助"])
app.include_router(rescues.router, prefix="/api/rescues", tags=["救助任务"])
app.include_router(feed.router, prefix="/api/feeds", tags=["投喂管理"])
app.include_router(upload.router, prefix="/api/uploads", tags=["文件上传下载"])
app.include_router(stats.router, prefix="/api/stats", tags=["数据统计"])


def page(name: str) -> FileResponse:
    return FileResponse(ROOT / name)


@app.get("/")
async def index():
    return page("index.html")


@app.get("/index.html")
async def index_html():
    return page("index.html")


@app.get("/login")
@app.get("/login.html")
async def login():
    return page("login.html")


@app.get("/register")
@app.get("/register.html")
async def register():
    return page("register.html")


@app.get("/pets")
@app.get("/pets.html")
async def pets_page():
    return page("pets.html")


@app.get("/adopt")
@app.get("/adopt.html")
async def adopt():
    return page("adopt.html")


@app.get("/rescue")
@app.get("/rescue.html")
async def rescue():
    return page("rescue.html")


@app.get("/feed")
@app.get("/feed.html")
async def feed_page():
    return page("feed.html")


@app.get("/profile")
@app.get("/profile.html")
async def profile():
    return page("profile.html")


@app.get("/admin")
@app.get("/admin.html")
async def admin():
    return page("admin.html")


app.mount("/background", StaticFiles(directory=ROOT / "background"), name="background")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)
