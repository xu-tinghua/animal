import os

# 数据库配置。优先读取环境变量；没有环境变量时使用下面的默认值。
# 你的 MySQL80 当前监听端口通常是 3306，密码请改成自己安装 MySQL 时设置的 root 密码。

DB_CONFIG = {
    "host": os.getenv("PET_DB_HOST", "localhost"),
    "port": int(os.getenv("PET_DB_PORT", "3307")),
    "user": os.getenv("PET_DB_USER", "root"),
    "password": os.getenv("PET_DB_PASSWORD", "051223"),
    "database": os.getenv("PET_DB_NAME", "pet_campus_system"),
    "charset": "utf8mb4",
}
