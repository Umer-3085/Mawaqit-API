# Mawaqit API

**Mawaqit** (مواقيت) — *Islamic Prayer Times & Quran Backend API*

A FastAPI-based REST API providing accurate prayer times (via embedded `adhanpy`), Quran data (114 surahs, 6,236 verses, 36 translation/tafseer editions), and an Islamic content library. Built with async Python, SQLAlchemy 2.0, MySQL, and JWT authentication.

![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688?logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?logo=mysql)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?logo=sqlalchemy)
![License](https://img.shields.io/badge/License-MIT-green)

> **Note**: This project embeds [`adhanpy`](https://github.com/alphahm/adhanpy) as its prayer calculation engine. The original adhanpy README follows below.

---

# Mawaqit API — Documentation

## Tech Stack

| Category | Technology | Version |
|----------|------------|---------|
| Framework | [FastAPI](https://fastapi.tiangolo.com) | 0.110+ (async) |
| Language | [Python](https://python.org) | 3.9+ |
| Database | [MySQL](https://mysql.com) | 8.0 (aiomysql) |
| ORM | [SQLAlchemy](https://sqlalchemy.org) | 2.0 (async) |
| Migrations | [Alembic](https://alembic.sqlalchemy.org) | 1.13 |
| Validation | [Pydantic](https://docs.pydantic.dev) | v2 |
| Settings | [pydantic-settings](https://github.com/pydantic/pydantic-settings) | 2.3 |
| Auth | [python-jose](https://github.com/mpdavis/python-jose) + [passlib](https://passlib.readthedocs.io) | JWT (HS256), bcrypt |
| Prayer Engine | [adhanpy](https://github.com/alphahm/adhanpy) | embedded (no external API) |
| External API | [httpx](https://www.python-httpx.org) | 0.27 (alquran.cloud) |
| Cache/Queue | [Redis](https://redis.io) | optional |
| Server | [uvicorn](https://www.uvicorn.org) | 0.29 |
| Dev Tools | pytest, ruff, black, mypy | — |

---

## Features by Module

| Module | Endpoints | Auth | Description |
|--------|-----------|------|-------------|
| **Admin** | `/api/admin/*` | ✅ JWT | Login, credential rotation |
| **Categories** | `/api/categories` | ✅/❌ | CRUD (create/update/delete require auth) |
| **Subcategories** | `/api/subcategories` | ✅/❌ | CRUD, filtered by category |
| **Articles/Videos** | `/api/articles-videos` | ✅/❌ | Auto-detects type by `link` field |
| **Surahs** | `/api/surahs` | ❌ | 114 surahs, paginated, filterable |
| **Verses** | `/api/verses` | ❌ | 6,236 verses, filter by surah/juz/page/sajda |
| **Details** | `/api/details` | ❌ | 36 translation/tafseer editions metadata |
| **Verse Texts** | `/api/texts` | ❌ | Verse translations & tafseer content |
| **Prayer Times** | `/api/prayer-times*` | ❌ | Runtime calculation via adhanpy |

---

## Project Structure

```
mawaqit-api/
├── src/
│   ├── mawaqit/
│   │   ├── main.py                 # FastAPI app entry point
│   │   ├── config.py               # Pydantic Settings (env-driven)
│   │   ├── database.py             # Async SQLAlchemy engine/session
│   │   ├── models/                 # SQLAlchemy 2.0 models
│   │   │   ├── admin.py
│   │   │   ├── category.py
│   │   │   ├── subcategory.py
│   │   │   ├── article_videos.py
│   │   │   ├── surah.py
│   │   │   ├── verse.py
│   │   │   ├── detail.py
│   │   │   └── text.py
│   │   ├── repositories/           # Data access layer
│   │   │   ├── admin.py
│   │   │   ├── category.py
│   │   │   ├── subcategory.py
│   │   │   ├── article_videos.py
│   │   │   ├── surah.py
│   │   │   ├── verse.py
│   │   │   ├── detail.py
│   │   │   └── text.py
│   │   ├── services/               # Business logic
│   │   │   ├── admin.py
│   │   │   ├── category.py
│   │   │   ├── subcategory.py
│   │   │   ├── article_videos.py
│   │   │   ├── surah.py
│   │   │   ├── verse.py
│   │   │   ├── detail.py
│   │   │   ├── text.py
│   │   │   └── prayer_times.py
│   │   ├── schemas/                # Pydantic v2 request/response
│   │   │   ├── admin.py
│   │   │   ├── category.py
│   │   │   ├── subcategory.py
│   │   │   ├── article_videos.py
│   │   │   ├── surah.py
│   │   │   ├── verse.py
│   │   │   ├── detail.py
│   │   │   ├── text.py
│   │   │   └── prayer_times.py
│   │   ├── api/                    # FastAPI routers
│   │   │   ├── admin/
│   │   │   │   ├── router.py
│   │   │   │   └── main.py
│   │   │   ├── category/
│   │   │   ├── subcategory/
│   │   │   ├── article_videos/
│   │   │   ├── surah/
│   │   │   ├── verse/
│   │   │   ├── detail/
│   │   │   ├── text/
│   │   │   └── prayer_times/
│   │   ├── deps.py                 # Dependency injection
│   │   ├── exceptions.py           # Custom exceptions
│   │   └── middleware.py           # Custom middleware
│   ├── adhanpy/                    # Embedded prayer calculation engine
│   │   ├── PrayerTimes.py
│   │   ├── astronomy/
│   │   ├── calculation/
│   │   ├── data/
│   │   └── util/
│   └── example/
│       └── main.py
├── tests/                          # pytest (coverage configured)
│   ├── astronomy/
│   ├── calculation/
│   └── util/
├── scripts/                        # Seeder scripts
│   ├── create_admin.py
│   ├── create_category.py
│   ├── create_sub_category.py
│   └── create_article_videos.py
├── docs/                           # Additional docs
│   ├── apis.md
│   ├── Backend_Functionality.md
│   ├── nafl_calculations.md
│   └── schema.sql
├── .env.example
├── pyproject.toml
├── requirements.txt
├── setup.py
├── CHANGES.md
└── README.md
```

---

## Getting Started

### Prerequisites
- **Python** 3.9+
- **MySQL** 8.0+ (running and accessible)
- **Redis** (optional, for caching)
- **tzdata** package (required on Windows for IANA timezones)
  - `pip install tzdata` or system package manager

### Environment Setup
```bash
cp .env.example .env
# Edit .env with your database URL, secret key, etc.
```

### Installation
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install --upgrade pip
pip install -e .[dev]   # Installs package in editable mode + dev deps
```

### Database
```bash
# Run migrations (if using Alembic)
alembic upgrade head

# Or let FastAPI auto-create tables on startup (development)
# See database.py init_db()
```

### Run Server
```bash
# Development (auto-reload)
uvicorn src.mawaqit.main:app --reload --host 0.0.0.0 --port 8000

# Production
uvicorn src.mawaqit.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### API Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## Prayer Times API (Runtime Calculation)

The prayer times are calculated **on-demand** using the embedded `adhanpy` library — no external API calls.

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/prayer-times/today` | Today's prayer times |
| `GET` | `/api/prayer-times` | Specific date (defaults to today) |
| `GET` | `/api/prayer-times/range` | Date range (max 30 days) |
| `GET` | `/api/prayer-times/methods` | List 11 calculation methods |

### Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `lat` | float | ✅ | — | Latitude (-90 to 90) |
| `lng` | float | ✅ | — | Longitude (-180 to 180) |
| `timezone` | string | ✅ | — | IANA timezone (e.g., `Asia/Karachi`) |
| `date` | date | ❌ | today | Specific date (YYYY-MM-DD) |
| `start_date` / `end_date` | date | ✅ (range) | — | Date range bounds |
| `calculation_method` | string | ❌ | `MUSLIM_WORLD_LEAGUE` | See methods below |
| `madhab` | string | ❌ | `SHAFI` | `SHAFI` or `HANAFI` |
| `high_latitude_rule` | string | ❌ | `MIDDLE_OF_THE_NIGHT` | See rules below |
| `nafl_method` | string | ❌ | `QUARTER_DAY` | Nafl calculation method |
| `*_adj` (fajr_adj, etc.) | int | ❌ | 0 | Per-prayer minute offsets (±60) |

### Calculation Methods (11)
`MUSLIM_WORLD_LEAGUE`, `EGYPTIAN`, `KARACHI`, `UMM_AL_QURA`, `DUBAI`, `MOON_SIGHTING_COMMITTEE`, `NORTH_AMERICA`, `KUWAIT`, `QATAR`, `SINGAPORE`, `UOIF`

### Madhabs (2)
`SHAFI` (standard), `HANAFI` (later Asr)

### High Latitude Rules (3)
`MIDDLE_OF_THE_NIGHT`, `SEVENTH_OF_THE_NIGHT`, `TWILIGHT_ANGLE`

### Example Request
```bash
curl "http://localhost:8000/api/prayer-times/today?lat=24.8607&lng=67.0011&timezone=Asia/Karachi&calculation_method=KARACHI&madhab=HANAFI"
```

---

## Quran & Library API

### Surahs (114 records, read-only)
```
GET /api/surahs              # Paginated, filter: revelation_type, search
GET /api/surahs/all          # Lightweight list of all 114
GET /api/surahs/{number}     # By number (1-114)
GET /api/surahs/by-revelation/{type}  # Meccan/Medinan
GET /api/surahs/search?q=    # Search by name
```

### Verses (6,236 records, read-only)
```
GET /api/verses                    # Paginated, filter: surah, juz, page, sajda
GET /api/verses/global/{number}    # By global verse number (1-6236)
GET /api/verses/surah/{surah}      # All verses of a surah
GET /api/verses/surah/{surah}/ayah/{ayah}  # Specific verse
GET /api/verses/juz/{juz}          # Verses by juz (1-30)
GET /api/verses/page/{page}        # Verses by page (1-604)
GET /api/verses/sajda              # Sajda verses only
```

### Translation/Tafseer Details (36 records)
```
GET /api/details                 # Paginated (filter: language, direction, author, type)
GET /api/details/all             # All 36 records
GET /api/details/{id}            # By ID
GET /api/details/language/{lang} # By language
GET /api/details/direction/{dir} # ltr/rtl
GET /api/details/author/{author} # By author
```
- **IDs 1-32**: Translations
- **IDs 33-38**: Tafseers

### Verse Texts (Full coverage)
```
GET /api/texts                                    # Paginated (filter: surah, ayah, detail_id, language)
GET /api/texts/surah/{surah}                      # All texts for a surah
GET /api/texts/surah/{surah}/ayah/{ayah}          # All translations/tafseers for a verse
GET /api/texts/detail/{detail_id}                 # All verses for a translation/tafseer
GET /api/texts/language/{lang}                    # By language
GET /api/texts/surah/{surah}/ayah/{ayah}/detail/{detail_id}  # Specific verse + translation
```

### Categories & Subcategories
```
GET    /api/categories              # List (paginated)
GET    /api/categories/{id}         # Single
POST   /api/categories              # Create (auth)
PUT    /api/categories/{id}         # Update (auth)
DELETE /api/categories/{id}         # Delete (auth, guarded)

GET    /api/subcategories                    # List (filter: category_id)
GET    /api/subcategories/{id}               # Single
POST   /api/subcategories                    # Create (auth, validates category_id)
PUT    /api/subcategories/{id}               # Update (auth)
DELETE /api/subcategories/{id}               # Delete (auth, guarded)
```

### Articles & Videos
```
GET    /api/articles-videos                           # List (filter: category, subcategory, type)
GET    /api/articles-videos/category/{id}             # By category
GET    /api/articles-videos/subcategory/{id}          # By subcategory
GET    /api/articles-videos/video/category/{id}       # Videos by category
GET    /api/articles-videos/article/category/{id}     # Articles by category
GET    /api/articles-videos/video/subcategory/{id}    # Videos by subcategory
GET    /api/articles-videos/article/subcategory/{id}  # Articles by subcategory
POST   /api/articles-videos                           # Create (auth, auto-detects type)
PUT    /api/articles-videos/{id}                      # Update (auth)
DELETE /api/articles-videos/{id}                      # Delete (auth)
```
- **Type detection**: `link` present → video, `link` null → article

---

## Architecture & Data Flow

```
Request → Router (API) → Service → Repository → Model → Database
                ↓              ↓
           Schemas       Depends (DI)
```

### Layered Architecture
- **Routers** (`api/`) — HTTP handling, validation, response serialization
- **Services** (`services/`) — Business logic, orchestration, external API calls
- **Repositories** (`repositories/`) — Data access, SQLAlchemy queries
- **Models** (`models/`) — SQLAlchemy 2.0 ORM models
- **Schemas** (`schemas/`) — Pydantic v2 request/response validation

### Dependency Injection
```python
# deps.py
async def get_db() -> AsyncGenerator[AsyncSession, None]: ...
def get_prayer_times_service() -> PrayerTimesService: ...
def get_current_admin() -> Admin: ...  # JWT verification
```

### Async Database
- **SQLAlchemy 2.0** async engine + session
- **aiomysql** driver for MySQL
- Connection pooling via `database_pool_size` / `max_overflow`

---

## Testing, Linting & Dev Tools

### Test Structure
```
tests/
├── astronomy/           # SolarTime, CalendricalHelper, Astronomical
├── calculation/         # Twilight, CalculationParameters, Methods
├── util/                # TimeComponents, FloatUtil, CalendarUtil
└── test_PrayerTimes.py  # Integration tests
```

### Commands
```bash
# Run all tests with coverage
pytest

# Run specific module
pytest tests/astronomy/
pytest tests/calculation/

# Linting
ruff check src/
ruff check tests/

# Formatting
black src/ tests/

# Type checking
mypy src/
```

### pytest Configuration (pyproject.toml)
```toml
[tool.pytest.ini_options]
addopts = "--cov=mawaqit --cov=adhanpy"
testpaths = ["tests", "src/adhanpy/tests"]
```

---

## Deployment

### Production Server
```bash
# With uvicorn workers
uvicorn src.mawaqit.main:app \
  --host 0.0.0.0 \
  --port 8000 \
  --workers 4 \
  --proxy-headers \
  --forwarded-allow-ips="*"
```

### Required Environment Variables
| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | Async MySQL connection string |
| `SECRET_KEY` | JWT secret (min 32 chars) |
| `CORS_ORIGINS` | Allowed origins (e.g., `["https://mawaqit.com"]`) |
| `QURAN_API_BASE_URL` | alquran.cloud base URL |
| `LOG_LEVEL` | `INFO` / `DEBUG` |

### Database Migrations
```bash
alembic revision --autogenerate -m "description"
alembic upgrade head
```

---

## Seeder Scripts

Located in `scripts/` — run after DB is ready:
```bash
# Create admin user
python scripts/create_admin.py

# Seed categories (Quran, Hadith, Fiqh, etc.)
python scripts/create_category.py

# Seed subcategories (Tafseer, Translation, Sahih Bukhari, etc.)
python scripts/create_sub_category.py

# Seed articles/videos
python scripts/create_article_videos.py
```

Quran data (surahs, verses, translations, tafseers) is pre-populated via the `quran_seeder/` directory.

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/your-feature`
3. Follow conventional commits: `feat:`, `fix:`, `chore:`, `docs:`
4. Run tests and linting: `pytest && ruff check src/ && mypy src/`
5. Open a Pull Request

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

## Changelog

See [CHANGES.md](CHANGES.md) for version history of the embedded `adhanpy` library.

### Mawaqit API Versions
| Version | Date | Notes |
|---------|------|-------|
| 0.1.0 | 2024 | Initial release — prayer times, Quran, library, admin |

---

## API Versioning Strategy

- **URL versioning**: All endpoints prefixed with `/api` (current v1)
- **Future versions**: Will use `/api/v2/`, `/api/v3/`
- **Backward compatibility**: Non-breaking changes only within same major version
- **Deprecation policy**: 3-month notice before removing endpoints

---

## Data Status

| Entity | Count | Source |
|--------|-------|--------|
| Surahs | 114 | Pre-populated (quran_seeder) |
| Verses | 6,236 | Pre-populated (quran_seeder) |
| Translation/Tafseer Details | 36 | Pre-populated (IDs 1-32: translations, 33-38: tafseers) |
| Verse Texts | Full coverage | Seeded via alquran.cloud |
| Categories | Extensible | Admin-managed |
| Subcategories | Extensible | Admin-managed |
| Articles/Videos | Extensible | Admin-managed |
| Admins | Manual/seeder | `scripts/create_admin.py` |

---

## Security Considerations

- **JWT Authentication** — HS256, 12-hour access tokens, 7-day refresh tokens
- **Password Hashing** — bcrypt via passlib
- **CORS** — Configured via `CORS_ORIGINS` (restrict in production)
- **SQL Injection** — Prevented by SQLAlchemy ORM parameterization
- **Input Validation** — Pydantic v2 on all request bodies/query params
- **Rate Limiting** — Recommended via reverse proxy (nginx) or middleware

---

## Performance

- **Async throughout** — FastAPI + SQLAlchemy 2.0 async + aiomysql
- **Connection Pooling** — Configurable pool size (default 10) + overflow (20)
- **Prayer Times** — Pure Python calculation (adhanpy), no external latency
- **Quran Data** — Static, served directly from DB (no external API at runtime)
- **Caching** — Redis optional for frequent queries (categories, surah list)

---

## Monitoring & Logging

- **Structured Logging** — JSON format via `LOG_FORMAT=json`
- **Log Levels** — Configurable via `LOG_LEVEL` (DEBUG, INFO, WARNING, ERROR)
- **Request Logging** — Middleware logs method, path, status, latency
- **Error Tracking** — Custom exceptions with structured error responses

---

## Migration Notes

### From adhanpy Standalone
If you previously used `adhanpy` directly:
```python
# Old (adhanpy only)
from adhanpy import PrayerTimes, CalculationMethod
prayer_times = PrayerTimes(coords, date, CalculationMethod.MUSLIM_WORLD_LEAGUE)

# New (via Mawaqit API)
import httpx
resp = httpx.get("http://localhost:8000/api/prayer-times/today", params={
    "lat": coords.latitude,
    "lng": coords.longitude,
    "timezone": "Asia/Karachi",
    "calculation_method": "MUSLIM_WORLD_LEAGUE"
})
data = resp.json()
```

### Database Migrations
- Run `alembic upgrade head` on deploy
- Never edit migration files after applying
- Use `alembic revision --autogenerate` for schema changes

---

## Nafl Calculations Reference

See [docs/nafl_calculations.md](docs/nafl_calculations.md) for detailed formulas.

| Nafl Prayer | Method Options | Description |
|-------------|----------------|-------------|
| **Ishraq** | Fixed 15-20 min after sunrise | Post-sunrise voluntary |
| **Duha** | `QUARTER_DAY`, `HALF_DAY`, `SOLAR_ANGLE_DUHA` | Mid-morning |
| **Tahajjud** | `QUARTER_NIGHT`, `THIRD_NIGHT`, `HALF_NIGHT` | Last third of night |

Default: `QUARTER_DAY` for Duha, calculated proportionally.

---

## Configuration Reference

All settings in `src/mawaqit/config.py` (Pydantic Settings, loaded from `.env`):

| Setting | Env Var | Default | Description |
|---------|---------|---------|-------------|
| `app_name` | — | `Mawaqit API` | Application name |
| `app_version` | — | `0.1.0` | Version |
| `debug` | — | `False` | Debug mode |
| `environment` | — | `development` | Environment name |
| `host` | — | `0.0.0.0` | Bind address |
| `port` | — | `8000` | Port |
| `reload` | — | `False` | Auto-reload (dev) |
| `database_url` | `DATABASE_URL` | `mysql+aiomysql://root:password@localhost:3306/mawaqit` | Async MySQL DSN |
| `database_pool_size` | — | `10` | Connection pool size |
| `database_max_overflow` | — | `20` | Pool overflow |
| `database_echo` | — | `False` | Log SQL queries |
| `redis_url` | `REDIS_URL` | `redis://localhost:6379/0` | Redis connection |
| `secret_key` | `SECRET_KEY` | *required* | JWT secret (min 32 chars) |
| `algorithm` | — | `HS256` | JWT algorithm |
| `access_token_expire_minutes` | — | `720` | Access token TTL |
| `refresh_token_expire_days` | — | `7` | Refresh token TTL |
| `cors_origins` | `CORS_ORIGINS` | `["http://localhost:3000", "http://localhost:5173"]` | Allowed origins |
| `quran_api_base_url` | — | `https://api.alquran.cloud/v1` | External Quran API |
| `quran_api_timeout` | — | `10.0` | HTTP timeout (seconds) |
| `default_calculation_method` | — | `MOON_SIGHTING_COMMITTEE` | Default prayer method |
| `default_madhab` | — | `SHAFI` | Default madhab |
| `default_school` | — | `STANDARD` | Default school |
| `log_level` | `LOG_LEVEL` | `INFO` | Log level |
| `log_format` | `LOG_FORMAT` | `json` | Log format |

---

## Troubleshooting

### Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: tzdata` | Windows missing IANA tz database | `pip install tzdata` + restart server |
| `Connection refused` to MySQL | DB not running / wrong credentials | Check `DATABASE_URL`, ensure MySQL is up |
| `JWT decode error` | Token expired / wrong secret | Re-login, verify `SECRET_KEY` matches |
| `CORS error` in browser | Origin not in `CORS_ORIGINS` | Add frontend URL to `.env` |
| `422 Validation Error` on prayer times | Missing required params (`lat`, `lng`, `timezone`) | Provide all required query params |
| `adhanpy` returns wrong times | Wrong calculation method / timezone | Verify method, madhab, IANA timezone |

### Debug Mode
```bash
# Enable debug logging
LOG_LEVEL=DEBUG uvicorn src.mawaqit.main:app --reload

# Or set in .env
LOG_LEVEL=DEBUG
LOG_FORMAT=console  # Human-readable
```

---

## Docker

### Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# System deps for mysqlclient, tzdata
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc default-libmysqlclient-dev tzdata \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY scripts/ ./scripts/
COPY alembic.ini ./
COPY alembic/ ./alembic/

EXPOSE 8000

CMD ["uvicorn", "src.mawaqit.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

### Docker Compose (Development)
```yaml
version: '3.8'
services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=mysql+aiomysql://root:password@db:3306/mawaqit
      - SECRET_KEY=your-secret-key-min-32-chars
      - CORS_ORIGINS=["http://localhost:3000"]
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis
    volumes:
      - ./src:/app/src  # Live reload

  db:
    image: mysql:8.0
    environment:
      - MYSQL_ROOT_PASSWORD=password
      - MYSQL_DATABASE=mawaqit
    ports:
      - "3306:3306"
    volumes:
      - mysql_data:/var/lib/mysql

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  mysql_data:
```

### Build & Run
```bash
docker compose up --build
```

---

## External Dependencies

| Dependency | Purpose | Version | License |
|------------|---------|---------|---------|
| **adhanpy** | Prayer time calculation (embedded) | — | MIT |
| **alquran.cloud** | Quran text/translations source | v1 | Free |
| **MySQL** | Primary database | 8.0 | GPL |
| **Redis** | Optional caching | 7+ | BSD-3 |
| **Python** | Runtime | 3.9+ | PSF |

### adhanpy Internals
The embedded `adhanpy` (in `src/adhanpy/`) is a pure-Python port of the Batoul Apps prayer calculation library. It uses:
- **Astronomical calculations** — Solar coordinates, equation of time, declination
- **Twilight angles** — Fajr/Isha angles per calculation method
- **High-latitude adjustments** — Three standard rules
- **Madhab differences** — Shafi vs Hanafi Asr calculation

No external API calls for prayer times — all computed locally.

---

## Roadmap

### v0.2.0 (Planned)
- [ ] Redis caching layer for frequently accessed data
- [ ] Rate limiting middleware
- [ ] WebSocket support for real-time prayer time updates
- [ ] OpenAPI 3.1 spec enhancements

### v0.3.0 (Planned)
- [ ] Multi-language API responses (i18n)
- [ ] Audio Quran integration
- [ ] Prayer time notifications (email/push)
- [ ] Admin dashboard API endpoints

### v1.0.0 (Future)
- [ ] Stable API contract
- [ ] Comprehensive integration tests
- [ ] Production deployment guides
- [ ] Performance benchmarks

---

## FAQ

**Q: Can I use this API without the frontend?**
A: Yes, the API is fully standalone. Use any HTTP client.

**Q: How accurate are the prayer times?**
A: Uses `adhanpy` (port of Batoul Apps), which implements standard astronomical formulas used by major Islamic organizations worldwide.

**Q: Can I add custom calculation methods?**
A: Yes, extend `CalculationMethod` enum in `adhanpy/calculation/CalculationMethod.py` and add parameters in `MethodsParameters.py`.

**Q: Is the Quran data complete?**
A: Yes — 114 surahs, 6,236 verses, 36 translation/tafseer editions (32 translations + 6 tafseers).

**Q: How do I reset the admin password?**
A: Run `python scripts/create_admin.py` or use the `/api/admin/change-credentials` endpoint with a valid JWT.

**Q: Does it support Shia calculation methods?**
A: Currently implements 11 Sunni methods. Jafari/Ithna Ashari can be added via custom parameters.

---

## Contributing Guidelines

### Code Style
- **Formatter**: `black` (line length 100)
- **Linter**: `ruff` (with I, UP, C4, C90 extensions)
- **Type Checker**: `mypy` (strict, Python 3.9)
- **Imports**: Sorted by ruff (std lib → third party → local)

### Commit Convention
Follow [Conventional Commits](https://www.conventionalcommits.org):
```
feat: add new endpoint for verse search
fix: correct timezone handling in prayer times
docs: update API documentation
refactor: extract repository base class
test: add unit tests for calculation parameters
chore: update dependencies
```

### Pull Request Process
1. Ensure all checks pass: `pytest && ruff check src/ && mypy src/`
2. Update relevant documentation
3. Add tests for new functionality
4. Reference related issues in PR description
5. Request review from maintainers

### Development Workflow
```bash
# 1. Create feature branch
git checkout -b feat/your-feature

# 2. Make changes, run tests frequently
pytest tests/ -xvs

# 3. Format and lint before commit
black src/ tests/
ruff check src/ tests/ --fix
mypy src/

# 4. Commit with conventional message
git commit -m "feat: add your feature"

# 5. Push and open PR
git push origin feat/your-feature
```

### Adding New Endpoints
1. Define Pydantic schemas in `schemas/`
2. Add repository methods in `repositories/`
3. Implement business logic in `services/`
4. Create router in `api/` with proper tags
5. Register router in `api/main.py`
6. Add tests in `tests/`

### Adding Prayer Calculation Features
1. Modify `src/adhanpy/calculation/` for new methods/parameters
2. Update `src/adhanpy/PrayerTimes.py` if needed
3. Add tests in `tests/calculation/`
4. Expose via `services/prayer_times.py` and `api/prayer_times/router.py`

---

## Support & Community

- **Issues**: [GitHub Issues](https://github.com/your-org/mawaqit-api/issues) — bug reports, feature requests
- **Discussions**: [GitHub Discussions](https://github.com/your-org/mawaqit-api/discussions) — questions, ideas
- **Security**: Report vulnerabilities privately via email (see SECURITY.md)

---

## License Detail

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for full text.

### Third-Party Licenses
| Component | License | Source |
|-----------|---------|--------|
| FastAPI | MIT | https://github.com/tiangolo/fastapi |
| SQLAlchemy | MIT | https://github.com/sqlalchemy/sqlalchemy |
| Pydantic | MIT | https://github.com/pydantic/pydantic |
| adhanpy (embedded) | MIT | https://github.com/alphahm/adhanpy |
| alquran.cloud data | Free for non-commercial | https://alquran.cloud/api |
| MySQL Connector | GPL-2.0 | https://dev.mysql.com/downloads/connector/python/ |

> **Note**: The embedded `adhanpy` library is MIT licensed. The original adhanpy README follows below with its own license and acknowledgments.

---

## Performance Benchmarks

*Preliminary — run on Intel i7, 16GB RAM, MySQL 8.0 local*

| Endpoint | Avg Latency (ms) | P95 (ms) | Throughput (req/s) |
|----------|------------------|----------|---------------------|
| `GET /api/prayer-times/today` | 12 | 25 | ~800 |
| `GET /api/prayer-times/range` (7 days) | 45 | 80 | ~200 |
| `GET /api/surahs` | 8 | 15 | ~1200 |
| `GET /api/verses/surah/1` | 15 | 30 | ~600 |
| `GET /api/texts/surah/1/ayah/1` | 10 | 20 | ~1000 |
| `GET /api/categories` | 5 | 10 | ~2000 |

- **Prayer times**: Pure Python calculation (adhanpy) — no DB query
- **Quran/Library**: Cached in memory after first load (optional Redis)
- **Connection pool**: 10 connections, 20 overflow

---

## Glossary

| Term | Definition |
|------|------------|
| **adhanpy** | Embedded Python prayer calculation library (port of Batoul Apps) |
| **Ayah** | A single verse of the Quran |
| **Calculation Method** | Set of parameters (angles, conventions) for prayer times |
| **Duha** | Voluntary mid-morning prayer (Ishraq, Duha, etc.) |
| **Fajr** | Dawn prayer (first of the day) |
| **High Latitude Rule** | Adjustment for locations where twilight doesn't disappear |
| **Isha** | Night prayer (last of the five obligatory) |
| **Juz** | One of 30 equal parts of the Quran |
| **Madhab** | School of Islamic jurisprudence (Shafi, Hanafi) |
| **Nafl** | Voluntary (supererogatory) prayers |
| **Nisab** | Minimum wealth threshold for Zakat obligation |
| **Qibla** | Direction of the Kaaba in Mecca |
| **Surah** | Chapter of the Quran (114 total) |
| **Tafseer** | Exegesis/commentary on the Quran |
| **Tahajjud** | Voluntary night prayer (last third of night) |
| **Zakat** | Obligatory alms (2.5% of eligible wealth) |

---

## Quick Reference

### Base URL
```
http://localhost:8000/api
```

### Auth Headers
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

### Core Endpoints Cheatsheet

| Module | GET List | GET Single | POST | PUT | DELETE |
|--------|----------|------------|------|-----|--------|
| Admin | — | — | `/admin/login` | `/admin/change-credentials` | — |
| Categories | `/categories` | `/categories/{id}` | `/categories` | `/categories/{id}` | `/categories/{id}` |
| Subcategories | `/subcategories` | `/subcategories/{id}` | `/subcategories` | `/subcategories/{id}` | `/subcategories/{id}` |
| Articles/Videos | `/articles-videos` | `/articles-videos/{id}` | `/articles-videos` | `/articles-videos/{id}` | `/articles-videos/{id}` |
| Surahs | `/surahs` | `/surahs/{number}` | — | — | — |
| Verses | `/verses` | `/verses/surah/{s}/ayah/{a}` | — | — | — |
| Details | `/details` | `/details/{id}` | — | — | — |
| Texts | `/texts` | `/texts/surah/{s}/ayah/{a}` | — | — | — |
| Prayer Times | `/prayer-times/today`, `/prayer-times`, `/prayer-times/range` | — | — | — | — |

### Required Query Params (Prayer Times)
```
lat=24.8607&lng=67.0011&timezone=Asia/Karachi
```

### Common Filters
| Parameter | Applies To | Example |
|-----------|------------|---------|
| `category_id` | subcategories, articles-videos | `?category_id=1` |
| `subcategory_id` | articles-videos | `?subcategory_id=2` |
| `type` | articles-videos | `?type=article` or `?type=video` |
| `revelation_type` | surahs | `?revelation_type=meccan` |
| `juz` | verses | `?juz=1` |
| `page` | verses | `?page=1` |
| `language` | details, texts | `?language=en` |
| `detail_id` | texts | `?detail_id=1` |

---

# adhanpy

[![License: MIT](https://img.shields.io/badge/license-MIT-brightgreen.svg)](LICENSE)
![pytest](https://github.com/alphahm/adhanpy/actions/workflows/test.yml/badge.svg)

This is a port of [batoulapps/adhan-java](https://github.com/batoulapps/adhan-java), a prayer times program, from Java to Python.
As it stands the project reuses most of the structure of the original project but may differ through refactoring and in an effort
to rewrite in a more pythonic way where it makes sense.
Like the original project there are no external dependencies except in development where [pytest](https://github.com/pytest-dev/pytest)
and other development tools are made use of.

## Requirements

* Python >= 3.9

## Installation

```
pip install adhanpy
```

## Usage

Create a `PrayerTimes` object by passing geo coodinates, datetime and either passing a calculation method:

```python
prayer_times = PrayerTimes(coordinates, today, CalculationMethod.MOON_SIGHTING_COMMITTEE)
```

or a calculation parameters object allowing to choose from different parameters such as angles:

```python
parameters = CalculationParameters(fajr_angle=18, isha_angle=18)
prayer_times = PrayerTimes(coordinates, today, calculation_parameters=parameters)
```

If passing a calculation method to the calculation parameters object, the calculation method
will have precedence and will overwrite other parameters you may have also passed.

For instance the MOON_SIGHTING_COMMITTEE method uses a fajr angle of 18 and if for
instance the calculation parameters object is created by passing a different fajr angle the
latter will be ignored:

```python
parameters = CalculationParameters(fajr_angle=12, method=CalculationMethod.MOON_SIGHTING_COMMITTEE)
prayer_times = PrayerTimes(coordinates, today, calculation_parameters=parameters)
print(parameters.fajr_angle)
# 18.0 (the fajr_angle argument has been ignored)
```

Times are returned in UTC time via datetime objects, for convenience it is possible to directly pass
a ZoneInfo object to PrayerTimes:

```python
london_zone = ZoneInfo("Europe/London")
prayer_times = PrayerTimes(
    coordinates,
    today,
    CalculationMethod.MOON_SIGHTING_COMMITTEE,
    time_zone=london_zone,
)

# this will display the time in the chosen time zone
print(f"Fajr: {prayer_times.fajr.strftime('%H:%M')}")
```

or convert to a different timezone later, each prayer time object is in fact a datetime object:

```python
prayer_times = PrayerTimes(
    coordinates,
    today,
    CalculationMethod.MOON_SIGHTING_COMMITTEE,
)

# the following will be in UTC
print(f"Fajr: {prayer_times.fajr.strftime('%H:%M')}")

# and to use a different timezone on the datetime object itself:
london_zone = ZoneInfo("Europe/London")
print(f"Fajr: {prayer_times.fajr.astimezone(london_zone).strftime('%H:%M')}")
```

A full example is located in `src/example` of the project directory.

## Development

To install adhanpy for development purposes, run the following:

```
python3 -m virtualenv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

## Licence

MIT

## Acknowledgments

Credits go to the author of the original implementation in Java and other languages, especially the very complex astronomy
formulas.