import logging
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path


def setup_logger():
    folder = Path("logs")
    folder.mkdir(parents=True, exist_ok=True)

    log_file = folder / "aktivitas.log"

    logger = logging.getLogger("Aplikasi")
    logger.setLevel(logging.INFO)

    # Mencegah handler dibuat berulang
    if not logger.handlers:
        handler = TimedRotatingFileHandler(
            filename=log_file,
            when="midnight",
            interval=1,
            backupCount=30,
            encoding="utf-8",
        )

        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


logger = setup_logger()

logger.info("Aplikasi dijalankan.")
logger.warning("Pengguna mencoba mengakses halaman terbatas.")
logger.error("Terjadi kesalahan saat memproses data.")

print("Aktivitas berhasil dicatat.")
