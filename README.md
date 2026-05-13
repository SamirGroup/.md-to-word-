# 📋 TEXNIK TOPSHIRIQ (TZ) — AvtoTester Platformasi

> **Loyiha nomi:** AvtoTester.uz  
> **Versiya:** 3.2.0  
> **Sana:** 2026-05-13  
> **Muallif:** Doniyor  
> **Holat:** Production  

---

## 📑 Mundarija

1. [Loyiha Umumiy Ma'lumoti](#1-loyiha-umumiy-malumoti)
2. [Texnologik Stek (Tech Stack)](#2-texnologik-stek)
3. [Tizim Arxitekturasi](#3-tizim-arxitekturasi)
4. [Ma'lumotlar Bazasi Sxemasi](#4-malumotlar-bazasi-sxemasi)
5. [Backend API Spetsifikatsiyasi](#5-backend-api-spetsifikatsiyasi)
6. [Autentifikatsiya va Avtorizatsiya](#6-autentifikatsiya-va-avtorizatsiya)
7. [Telegram Bot Moduli](#7-telegram-bot-moduli)
8. [Frontend (Mobile Web App)](#8-frontend-mobile-web-app)
9. [Admin Panel](#9-admin-panel)
10. [Test Tizimi va Imtihon Logikasi](#10-test-tizimi-va-imtihon-logikasi)
11. [Obuna va Foydalanuvchi Boshqaruvi](#11-obuna-va-foydalanuvchi-boshqaruvi)
12. [Fayl va Media Boshqaruvi](#12-fayl-va-media-boshqaruvi)
13. [Xavfsizlik](#13-xavfsizlik)
14. [Deploy va Infrastruktura](#14-deploy-va-infrastruktura)
15. [API Endpoint'lar To'liq Ro'yxati](#15-api-endpointlar-toliq-royxati)
16. [Loyiha Fayl Strukturasi](#16-loyiha-fayl-strukturasi)
17. [Kelajakdagi Rivojlantirish (Roadmap)](#17-kelajakdagi-rivojlantirish)

---

## 1. Loyiha Umumiy Ma'lumoti

### 1.1 Loyiha Maqsadi

**AvtoTester.uz** — bu avtomobil haydash guvohnomasi imtihoniga tayyorgarlik ko'rish uchun mo'ljallangan to'liq xususiyatli onlayn test platformasi. Platforma Telegram Mini App sifatida ishlaydi va foydalanuvchilarga O'zbekiston Yo'l Harakati Qoidalari (YHQ) bo'yicha testlarni ishlash, natijalarni kuzatish va imtihonga tayyor bo'lish imkonini beradi.

### 1.2 Maqsadli Auditoriya

| Foydalanuvchi turi | Tavsif |
|---|---|
| **Talabalar (STUDENT)** | Haydovchilik guvohnomasi olishni rejalashtirayotgan shaxslar |
| **Adminlar (ADMIN)** | Platformani boshqaruvchi va test kontentini yaratuvchi shaxslar |

### 1.3 Asosiy Funksiyalar

- ✅ Mavzu bo'yicha test ishlash (THEME)
- ✅ Bilet bo'yicha test ishlash (TICKET)
- ✅ Erkin test ishlash (SETTEST)
- ✅ Imtihon rejimida test topshirish (EXAM) — 20 ta savol, 20 daqiqa, max 3 xato
- ✅ Foydalanuvchi natijalarini kuzatish va statistika
- ✅ Test tarixi ko'rish
- ✅ Telegram Mini App orqali to'liq integratsiya
- ✅ Admin panel: test, bilet, mavzu, foydalanuvchi boshqaruvi
- ✅ 1 oylik obuna tizimi
- ✅ Bir qurilmadan kirish nazorati (Single Device Policy)

---

## 2. Texnologik Stek

### 2.1 Backend

| Texnologiya | Versiya | Maqsad |
|---|---|---|
| **Python** | 3.11+ | Asosiy dasturlash tili |
| **Django** | 5.2.7 | Web framework |
| **Django REST Framework** | 3.16.1 | REST API |
| **drf-spectacular** | 0.29.0 | OpenAPI/Swagger dokumentatsiyasi |
| **django-cors-headers** | 4.9.0 | CORS sozlamalari |
| **Pillow** | 12.0.0 | Rasmlarni qayta ishlash |
| **python-dotenv** | 1.2.1 | Environment o'zgaruvchilari |
| **SQLite3** | — | Ma'lumotlar bazasi (production) |

### 2.2 Telegram Bot

| Texnologiya | Versiya | Maqsad |
|---|---|---|
| **aiogram** | 3.7 | Telegram Bot Framework |
| **aiohttp** | — | Asinxron HTTP so'rovlar |

### 2.3 Frontend (Mobile Web App)

| Texnologiya | Versiya | Maqsad |
|---|---|---|
| **React** | 19.1.1 | UI framework |
| **TypeScript** | 5.9.3 | Tip xavfsiz dasturlash |
| **Vite** | 7.1.7 | Build tool va dev server |
| **TailwindCSS** | 4.1.16 | CSS framework |
| **React Router DOM** | 7.9.5 | Sahifalar navigatsiyasi |
| **Lucide React** | 0.553.0 | Ikonkalar kutubxonasi |

### 2.4 Infratuzilma

| Xizmat | Maqsad |
|---|---|
| **Cloudflare Tunnel** | HTTPS tunneling (development) |
| **Telegram Mini Apps** | Frontend platforma sifatida |
| **Django Admin** | Server-side admin panel |

---

## 3. Tizim Arxitekturasi

### 3.1 Umumiy Arxitektura Diagrammasi

```mermaid
graph TB
    subgraph "Foydalanuvchi Interfeysi"
        TG["📱 Telegram App"]
        MA["🌐 Mini App (React)"]
    end
    
    subgraph "Backend Servislari"
        API["⚙️ Django REST API"]
        BOT["🤖 Telegram Bot (aiogram)"]
        ADM["🛡️ Django Admin Panel"]
    end
    
    subgraph "Ma'lumotlar Qatlami"
        DB["💾 SQLite Database"]
        FS["📁 Media Files (images/)"]
    end
    
    TG --> BOT
    TG --> MA
    MA --> API
    BOT --> API
    ADM --> DB
    API --> DB
    API --> FS
```

### 3.2 Komponentlar O'zaro Aloqasi

```mermaid
sequenceDiagram
    participant U as Foydalanuvchi
    participant T as Telegram
    participant B as Bot (aiogram)
    participant F as Frontend (React)
    participant A as API (Django)
    participant D as SQLite DB
    
    U->>T: /start buyrug'i
    T->>B: Xabar yuborish
    B->>U: Mini App tugmasini ko'rsatish
    U->>F: Mini App ochish
    F->>A: POST /api/auth/login/
    A->>D: Foydalanuvchini tekshirish
    D-->>A: User ma'lumotlari
    A-->>F: Token qaytarish
    F->>A: POST /api/start_tests/start_exam/
    A->>D: Test yaratish
    D-->>A: Result + TestSheets
    A-->>F: Test ma'lumotlari
    F->>A: POST /api/solve_tests/{id}/answer/
    A->>D: Javobni saqlash
    A-->>F: Natija
```

### 3.3 Arxitektura Qatlamlari

| Qatlam | Tarkib | Fayl(lar) |
|---|---|---|
| **Presentation** | React komponentlari + TailwindCSS | `src/pages/`, `src/components/` |
| **Routing** | React Router DOM v7 | `src/routes/AppRoutes.tsx` |
| **API Client** | Custom `ServerConnection` class | `src/utils/Backend.tsx` |
| **API Gateway** | DRF ViewSets + APIViews | `api/views/` |
| **Business Logic** | Decorators + Model methods | `api/decorators.py`, `api/models.py` |
| **Serialization** | DRF Serializers | `api/serializers.py` |
| **Data Access** | Django ORM | `api/models.py` |
| **Database** | SQLite3 | `db.sqlite3` |

---

## 4. Ma'lumotlar Bazasi Sxemasi

### 4.1 ER Diagramma

```mermaid
erDiagram
    User ||--o{ Result : "has many"
    User ||--o| UserSession : "has one"
    Result ||--o{ TestSheet : "contains"
    Test ||--o{ Variant : "has many"
    Test ||--o{ TestSheet : "referenced in"
    Test }o--|| Ticket : "belongs to"
    Test }o--o| Theme : "optionally belongs to"
    Test }o--o| Variant : "correct_answer"
    TestSheet }o--o| Variant : "current_answer"
    
    User {
        int id PK
        string username UK
        string password
        string full_name
        string role "ADMIN | STUDENT"
        boolean ruxsat "True/False"
        string photo_url "nullable"
        datetime activated_at
        boolean is_staff
        boolean is_superuser
        boolean is_active
        datetime date_joined
        datetime last_login
    }
    
    Theme {
        int id PK
        string name
    }
    
    Ticket {
        int id PK
        string name
    }
    
    Test {
        int id PK
        text value
        int correct_answer_id FK "nullable"
        image image "nullable"
        boolean active "default: False"
        int theme_id FK "nullable"
        int ticket_id FK
        datetime created_at
    }
    
    Variant {
        int id PK
        text value
        int test_id FK
        datetime created_at
    }
    
    Result {
        int id PK
        int user_id FK
        text description
        int test_length
        int true_answers "default: 0"
        int incorrect_answers "default: 0"
        string test_type "THEME|EXAM|TICKET|SETTEST"
        boolean finished "default: False"
        datetime start_time
        datetime end_time "nullable"
    }
    
    TestSheet {
        int id PK
        int result_id FK
        int test_id FK
        json variant_orders "nullable"
        int current_answer_id FK "nullable"
        boolean selected "default: False"
        boolean successful "nullable"
        datetime created_at
    }
    
    UserSession {
        int id PK
        int user_id FK "unique"
        uuid token UK
        string device_info "nullable"
        string ip_address "nullable"
        datetime created_at
        datetime updated_at
    }
    
    Data {
        int id PK
        string key UK
        string value
    }
```

### 4.2 Modellar Tavsifi

#### 4.2.1 `User` (Custom AbstractUser)
- Django `AbstractUser` dan kengaytirilgan
- 1 oylik obuna tizimi (`activated_at` + `is_expired()`)
- Admin va Superuser'lar uchun muddat cheklanmaydi
- `ruxsat` maydoni — imtihon rejimiga kirish ruxsati

#### 4.2.2 `Theme` (Mavzu)
- Test mavzulari (YHQ bo'limlari)
- Testlar mavzu bo'yicha guruhlanadi

#### 4.2.3 `Ticket` (Bilet)
- Imtihon biletlari
- Har bir test biletga majburiy bog'langan

#### 4.2.4 `Test` (Test Savoli)
- Savol matni (`value`) + ixtiyoriy rasm (`image`)
- `correct_answer` — to'g'ri javob varianti (FK)
- `active` — faqat to'g'ri javob belgilangan testlar faol bo'lishi mumkin
- Rasm o'chirilganda fayl ham o'chiriladi (custom `delete()`, `save()`)

#### 4.2.5 `Variant` (Javob Varianti)
- Test savoli uchun javob varianti
- Bir testda cheksiz variant bo'lishi mumkin

#### 4.2.6 `Result` (Natija)
- Test sessiyasining yakuni
- 4 xil test turi: `THEME`, `EXAM`, `TICKET`, `SETTEST`
- `finished` — test tugatilganmi
- Vaqt ma'lumotlari: `start_time`, `end_time`

#### 4.2.7 `TestSheet` (Test Varag'i)
- Alohida test savoliga foydalanuvchi javobi
- `variant_orders` — variantlar tartibi (JSON, aralash)
- `successful` — javob to'g'ri/xato/hali belgilanmagan

#### 4.2.8 `UserSession` (Foydalanuvchi Sessiyasi)
- Har bir foydalanuvchi uchun bitta sessiya (OneToOne)
- UUID asosida token
- Qurilma va IP ma'lumotlarini saqlaydi

#### 4.2.9 `Data` (Sozlamalar)
- Key-value formatida platformaning umumiy sozlamalari
- Telegram, Instagram, YouTube link'lari
- Telefon raqami

---

## 5. Backend API Spetsifikatsiyasi

### 5.1 Asosiy Konfiguratsiya

| Parametr | Qiymat |
|---|---|
| **Framework** | Django 5.2.7 + DRF 3.16.1 |
| **Base URL** | `https://api.avtotester.uz/api/` |
| **Auth Method** | Custom UUID Token (Header: `Authorization: <token>`) |
| **API Docs** | Swagger: `/` (root), Redoc: `/api/redoc/` |
| **Timezone** | `Asia/Tashkent` |
| **Max Upload** | 50 MB (`FILE_UPLOAD_MAX_MEMORY_SIZE`) |

### 5.2 Parsers

```python
DEFAULT_PARSER_CLASSES = [
    'rest_framework.parsers.JSONParser',
    'rest_framework.parsers.FormParser',
    'rest_framework.parsers.MultiPartParser',
    'rest_framework.parsers.FileUploadParser',
]
```

### 5.3 Response Formatlari

Barcha API endpointlar **JSON** formatida javob qaytaradi:

**Muvaffaqiyatli javob:**
```json
{
    "message": "Success description",
    "data": { ... }
}
```

**Xatolik javobi:**
```json
{
    "detail": "Error description",
    "code": "ERROR_CODE"
}
```

---

## 6. Autentifikatsiya va Avtorizatsiya

### 6.1 Login Jarayoni

```mermaid
flowchart TD
    A[POST /api/auth/login/] --> B{Username/Password to'g'ri?}
    B -- Yo'q --> C[400: Invalid credentials]
    B -- Ha --> D{User active?}
    D -- Yo'q --> E[400: Deactivated]
    D -- Ha --> F{Obuna muddati tugaganmi?}
    F -- Ha --> G[403: EXPIRED kodi]
    F -- Yo'q --> H{Boshqa qurilmadan kirilganmi?}
    H -- Ha --> I{force_login = true?}
    I -- Yo'q --> J["403: DEVICE_CONFLICT kodi<br/>(boshqa qurilma haqida xabar)"]
    I -- Ha --> K[Eski sessiyani o'chirish<br/>Yangi token yaratish]
    H -- Yo'q --> L[Token yaratish / mavjudini qaytarish]
    K --> M[200: token qaytarish]
    L --> M
```

### 6.2 Token Tizimi

| Xususiyat | Tavsif |
|---|---|
| **Token turi** | UUID v4 |
| **Saqlash** | `UserSession` modeli (server-side) |
| **Client-side** | `localStorage` ("token" kaliti) |
| **Yuborish** | Header: `Authorization: <token>` yoki `Token <token>` yoki `Bearer <token>` |
| **Sessiya soni** | Foydalanuvchi uchun 1 ta (Single Device) |

### 6.3 Ruxsat Dekoratorlari

#### `@user_required`
- Token orqali autentifikatsiya tekshiradi
- `request.user` ni o'rnatadi
- 401 qaytaradi agar token noto'g'ri

#### `@admin_required`
- `@user_required` + admin rol tekshiruvi
- `is_staff == True` YOKI `role == "ADMIN"` bo'lishi kerak
- 403 qaytaradi agar admin emas

### 6.4 Logout

- `POST /api/auth/logout/`
- `device_info` ni `None` ga o'rnatadi (sessiya saqlanadi)
- Token o'chirilmaydi, faqat qurilma ma'lumoti tozalanadi

---

## 7. Telegram Bot Moduli

### 7.1 Umumiy Ma'lumot

| Parametr | Qiymat |
|---|---|
| **Framework** | aiogram 3.7 |
| **Bot nomi** | AutoTest Bot |
| **Versiya** | 3.2.0 |
| **Parse mode** | HTML |
| **Polling** | Long Polling |

### 7.2 Bot Buyruqlari

| Buyruq | Tavsif |
|---|---|
| `/start` | Botni ishga tushirish, Mini App tugmasini ko'rsatish |
| `/help` | Yordam ma'lumotlari |
| `/info` | Bot haqida ma'lumot |

### 7.3 Xabar Boshqaruvi

Bot "toza chat" tamoyilida ishlaydi:
1. Foydalanuvchi xabarini o'chirish (birinchi xabardan tashqari)
2. Eski bot xabarini o'chirish
3. Yangi xabarni yuborish
4. Yangi xabar ID'sini saqlash

### 7.4 Inline Keyboard Tuzilmasi

**Oddiy foydalanuvchi uchun:**
```
[🚗 Test ishlash uchun bosing] (WebApp)
[📚 Yordam] [ℹ️ Ma'lumot]
[⚠️ Xatolik haqida xabar bering]
```

**Admin foydalanuvchi uchun:**
```
[🚗 Test boshlash] (WebApp)
[📊 Dashboard] [👥 Foydalanuvchilar] (WebApp)
[📈 Statistika] [📋 Natijalar] (WebApp)
[📚 Mavzular] [🎫 Biletlar] (WebApp)
[📝 Testlar] [📞 Murojatlar] (WebApp)
[📚 Yordam] [ℹ️ Ma'lumot]
```

### 7.5 Admin Teklifi

Admin foydalanuvchilari `ADMIN_IDS` ro'yxatida belgilangan Telegram ID'lar bo'yicha aniqlanadi. Admin uchun alohida start xabar va kengaytirilgan keyboard ko'rsatiladi.

### 7.6 Callback Handler'lar

| Callback Data | Harakat |
|---|---|
| `help` | Yordam sahifasini ko'rsatish |
| `info` | Bot ma'lumotlarini ko'rsatish |
| `error_report` | Xatolik haqida xabar berish sahifasi |
| `back_to_start` | Bosh sahifaga qaytish |

---

## 8. Frontend (Mobile Web App)

### 8.1 Loyiha Tuzilishi

```
MobileAvtotester.uz/
├── src/
│   ├── App.tsx                    # Asosiy komponent
│   ├── main.tsx                   # Entry point
│   ├── index.css                  # Global stiller
│   ├── components/
│   │   ├── Layout/
│   │   │   ├── Layout.tsx         # Asosiy layout wrapper
│   │   │   ├── Header.tsx         # Sarlavha komponenti
│   │   │   └── Footer.tsx         # Pastki qism
│   │   └── Ui/                    # Qayta foydalaniladigan UI komponentlar
│   ├── pages/
│   │   ├── Auth/
│   │   │   └── Login.tsx          # Login sahifasi
│   │   ├── Dashboard/
│   │   │   ├── Dashboard.tsx      # Asosiy boshqaruv paneli
│   │   │   ├── ByTheme/ByTheme.tsx    # Mavzu bo'yicha testlar
│   │   │   ├── ByTicket/ByTicket.tsx  # Bilet bo'yicha testlar
│   │   │   ├── SetTests/SetTests.tsx  # Erkin testlar
│   │   │   ├── Exam/Exam.tsx          # Imtihon rejimi
│   │   │   ├── Solve.tsx              # Test yechish sahifasi
│   │   │   ├── TestResult.tsx         # Natijalar sahifasi
│   │   │   ├── Statistics.tsx         # Statistika sahifasi
│   │   │   └── History/
│   │   │       ├── History.tsx        # Tarix ro'yxati
│   │   │       └── HistoryReview.tsx  # Tarix tafsilotlari
│   │   ├── Admin/
│   │   │   ├── AdminDashboard.tsx     # Admin bosh sahifa
│   │   │   └── components/
│   │   │       ├── UserManagement.tsx          # Foydalanuvchilar boshqaruvi
│   │   │       ├── UsersStatisticsManagement.tsx  # Statistika boshqaruvi
│   │   │       ├── ThemeManagement.tsx         # Mavzular boshqaruvi
│   │   │       ├── TicketManagement.tsx        # Biletlar boshqaruvi
│   │   │       ├── TestsManagement.tsx         # Testlar boshqaruvi
│   │   │       ├── ConnectionsManagement.tsx   # Murojatlar boshqaruvi
│   │   │       └── EndResults.tsx              # Natijalar boshqaruvi
│   │   ├── profile/
│   │   │   └── Profile.tsx        # Profil sahifasi
│   │   ├── About/About.tsx        # Haqida sahifasi
│   │   ├── Home/Home.tsx          # Bosh sahifa
│   │   └── Others/
│   │       ├── Connections.tsx    # Bog'lanish sahifasi
│   │       └── NotFound.tsx       # 404 sahifasi
│   ├── routes/
│   │   └── AppRoutes.tsx         # Marshrut konfiguratsiyasi
│   └── utils/
│       ├── Backend.tsx           # API ulanish sinfi
│       ├── Admin.tsx             # Admin yordamchi funksiyalari
│       └── latinToCyrillic.tsx   # Lotindan kirilga konvertor
├── index.html
├── package.json
├── vite.config.ts
├── tsconfig.json
└── .env                          # VITE_BACKEND_URL
```

### 8.2 Routing Tizimi

| Marshrut | Komponent | Autentifikatsiya |
|---|---|---|
| `/` | `Dashboard` | Yo'q (public) |
| `/login` | `Login` | Yo'q |
| `/about` | `About` | Yo'q |
| `/connections` | `Connections` | Yo'q |
| `/profile` | `Profile` | ✅ Talab qilinadi |
| `/themes` | `ByTheme` | ✅ Talab qilinadi |
| `/tickets` | `ByTicket` | ✅ Talab qilinadi |
| `/settests` | `SetTests` | ✅ Talab qilinadi |
| `/exam` | `ExamAutoStart` | ✅ Talab qilinadi |
| `/testresult/:result_id` | `SolveTest` | ✅ Talab qilinadi |
| `/test_result/:result_id` | `TestResult` | ✅ Talab qilinadi |
| `/statistics` | `Statistics` | ✅ Talab qilinadi |
| `/history` | `History` | ✅ Talab qilinadi |
| `/history/:result_id` | `HistoryReview` | ✅ Talab qilinadi |
| `/admin/*` | `AdminDashboard` | ✅ Admin token |
| `*` | `NotFound` | Yo'q |

### 8.3 API Client (`ServerConnection`)

Frontend-dan backendga barcha HTTP so'rovlar `ServerConnection` sinfi orqali amalga oshiriladi:

```typescript
class ServerConnection {
    baseUrl: string;              // Backend URL
    auth: { token: string };      // Token saqlash
    user: { full_name, role };    // Joriy foydalanuvchi

    // HTTP metodlari
    requestGet<T>(url): Promise<T>;
    requestPost<T>(url, data): Promise<T>;
    requestPut<T>(url, data): Promise<T>;
    requestPatch<T>(url, data): Promise<T>;
    requestDelete<T>(url): Promise<T>;

    // Autentifikatsiya
    checkAuth(): boolean;
    login(username, password, forceLogin?): Promise;
    logout(): Promise;

    // Profil
    getProfile(): Promise<User>;
    updateProfile(data): Promise<User>;
}
```

### 8.4 Autentifikatsiya Holati Boshqaruvi

- `App.tsx` da `isAuthenticated` state `server.checkAuth()` orqali boshqariladi
- `AppRoutes` ga `auth` prop sifatida uzatiladi
- Himoyalangan marshrutlar: `auth ? <Component /> : <Login />`
- Admin marshrutlar: `AdminRoute` wrapper `localStorage` token tekshiradi

### 8.5 Telegram Mini App Integratsiyasi

- Foydalanuvchi rasm URL'i `window.Telegram.WebApp.initDataUnsafe.user.photo_url` orqali olinadi
- Login paytida `photo_url` serverga yuboriladi

---

## 9. Admin Panel

### 9.1 Django Admin Panel

Django standart admin paneli kengaytirilgan holda ishlatiladi:

| Model | Admin sinfi | Maxsus funksiyalar |
|---|---|---|
| `User` | `UserAdmin` | Rol, ruxsat, staff filtrlari |
| `Theme` | `ThemeAdmin` | Test soni, muammoli testlar badge, TestInline |
| `Ticket` | `TicketAdmin` | Test soni, TestInline |
| `Test` | `TestAdmin` | `VariantInline`, rasm preview, activate/deactivate actions |
| `BrokenTestProxy` | `BrokenTestAdmin` | Faqat muammoli testlar, tuzatish havolasi |
| `Variant` | `VariantAdmin` | To'g'ri javob badge |
| `Result` | `ResultAdmin` | Foizli natija, rangli ko'rsatkich |
| `UserSession` | `UserSessionAdmin` | Token preview |
| `TestSheet` | `TestSheetAdmin` | Status badge |

### 9.2 Frontend Admin Panel

React-da qurilgan admin panel quyidagi bo'limlardan iborat:

| Bo'lim | Komponent | Funksiyalar |
|---|---|---|
| **Dashboard** | `AdminDashboard.tsx` | Umumiy statistika |
| **Foydalanuvchilar** | `UserManagement.tsx` | CRUD, ruxsat berish |
| **Statistika** | `UsersStatisticsManagement.tsx` | Foydalanuvchi natijalari |
| **Natijalar** | `EndResults.tsx` | Imtihon natijalari |
| **Mavzular** | `ThemeManagement.tsx` | CRUD |
| **Biletlar** | `TicketManagement.tsx` | CRUD |
| **Testlar** | `TestsManagement.tsx` | CRUD, rasm yuklash, variant boshqaruvi |
| **Murojatlar** | `ConnectionsManagement.tsx` | Aloqa ma'lumotlarini boshqarish |

### 9.3 Admin API Endpointlari

Barcha admin endpointlar `@admin_required` dekorator bilan himoyalangan:

| Metod | Endpoint | Tavsif |
|---|---|---|
| GET | `/api/admin/user/` | Barcha foydalanuvchilar ro'yxati |
| POST | `/api/admin/user/` | Yangi foydalanuvchi yaratish |
| GET | `/api/admin/user/{id}/` | Foydalanuvchi ma'lumotlari |
| PUT | `/api/admin/user/{id}/` | Foydalanuvchini yangilash |
| DELETE | `/api/admin/user/{id}/` | Foydalanuvchini o'chirish |
| GET | `/api/admin/statistics/` | Umumiy statistika (users, themes, tickets, tests) |
| GET | `/api/admin/all_users_stats/` | Barcha foydalanuvchilar statistikasi |
| POST | `/api/admin/all_users_stats/` | Foydalanuvchi natijalarini o'chirish |
| GET | `/api/admin/user_statistics/{user_id}/` | Bitta foydalanuvchi statistikasi |

---

## 10. Test Tizimi va Imtihon Logikasi

### 10.1 Test Turlari

| Tur | Enum | Tavsif | Cheklovlar |
|---|---|---|---|
| **THEME** | `THEME` | Mavzu bo'yicha test | Mavzudagi barcha faol testlar |
| **TICKET** | `TICKET` | Bilet bo'yicha test | Biletdagi barcha faol testlar |
| **SETTEST** | `SETTEST` | Erkin test | Foydalanuvchi tanlagan sondagi random testlar |
| **EXAM** | `EXAM` | Imtihon rejimi | 20 savol, 20 daqiqa, max 3 xato |

### 10.2 Imtihon Rejimi Qoidalari

```mermaid
flowchart TD
    A[Exam boshlash] --> B[20 ta random test tanlash]
    B --> C[Result yaratish]
    C --> D[TestSheet'lar yaratish]
    D --> E{Savol ko'rsatish}
    E --> F[Javob tanlash]
    F --> G{To'g'rimi?}
    G -- Ha --> H[true_answers += 1]
    G -- Yo'q --> I[incorrect_answers += 1]
    H --> J{Vaqt tugadimi? 20 daqiqa}
    I --> K{3 ta xatoga yetdimi?}
    K -- Ha --> L["❌ Imtihon tugatildi<br/>(3 xato qoidasi)"]
    K -- Yo'q --> J
    J -- Ha --> M["⏰ Imtihon tugatildi<br/>(vaqt tugashi)"]
    J -- Yo'q --> E
    E --> N{Barcha savollarga javob berildimi?}
    N -- Ha --> O["✅ Imtihon tugatildi"]
```

### 10.3 O'tish Mezoni

- Imtihon 20 ta savoldan iborat
- O'tish uchun minimum **18 ta to'g'ri javob** talab qilinadi
- 3 ta noto'g'ri javob — imtihon avtomatik tugatiladi
- 20 daqiqa vaqt limiti

### 10.4 Test Boshlash Jarayoni

1. Foydalanuvchining tugatilmagan testlari o'chiriladi (`finished=False`)
2. Testlar DB'dan tanlanadi (faol testlar: `active=True`)
3. `Result` obyekti yaratiladi
4. Har bir test uchun `TestSheet` yaratiladi
5. Variantlar tartibi `variant_orders` JSON da saqlanadi

### 10.5 Javob Berish Jarayoni

1. `TestSheet` topiladi (foydalanuvchi va test bo'yicha)
2. Test tugatilganmi tekshiriladi
3. Exam uchun vaqt cheklovi tekshiriladi (20 daqiqa)
4. Bitta savolga faqat bitta javob berish mumkin (`selected` flag)
5. Javob to'g'riligi tekshiriladi (`variant.id == test.correct_answer_id`)
6. Natija yangilanadi (`true_answers` yoki `incorrect_answers`)
7. To'g'ri javob varianti qaytariladi

---

## 11. Obuna va Foydalanuvchi Boshqaruvi

### 11.1 Obuna Tizimi

| Parametr | Qiymat |
|---|---|
| **Muddat** | 30 kun |
| **Boshlanish** | `activated_at` maydoni |
| **Tekshirish** | `is_expired()` metodi |
| **Qayta faollashtirish** | `reactivate()` metodi |
| **Qolgan kunlar** | `days_remaining()` metodi |

### 11.2 Obuna Cheklovlari

- **Admin va Staff foydalanuvchilar** — obuna muddati cheklanmaydi (`return False`)
- Login paytida obuna muddati tekshiriladi
- Muddat tugagan foydalanuvchi login qila olmaydi (403: EXPIRED)

### 11.3 Foydalanuvchi Rollari

| Rol | Enum | Ruxsatlar |
|---|---|---|
| `STUDENT` | `RoleChoices.STUDENT` | Testlarni ishlash, natijalarni ko'rish |
| `ADMIN` | `RoleChoices.ADMIN` | Barcha student ruxsatlari + admin boshqaruvi |

### 11.4 Foydalanuvchi Yaratish va Boshqarish

- Admin foydalanuvchi yaratadi: `POST /api/admin/user/`
- Parol `create_user()` orqali hash qilinadi
- Admin o'zini o'zi o'zgartira olmaydi
- Superuser (staff) foydalanuvchilarni o'chirib bo'lmaydi

---

## 12. Fayl va Media Boshqaruvi

### 12.1 Rasm Saqlash

| Parametr | Qiymat |
|---|---|
| **Saqlash joyi** | `media/images/` |
| **Max hajm** | 5 MB |
| **Ruxsat etilgan formatlar** | JPG, JPEG, PNG, GIF, BMP, WebP |
| **Upload** | `PATCH /api/admin/test/{id}/` (multipart/form-data) |
| **Delete** | Bo'sh PATCH so'rovi (image yo'q) |

### 12.2 Rasm Xulq-atvori

- Yangi rasm yuklanganda eski rasm avtomatik o'chiriladi (model `save()`)
- Test o'chirilganda rasm fayli ham o'chiriladi (model `delete()`)
- Rasm URL'i to'liq `build_absolute_uri()` orqali qaytariladi

---

## 13. Xavfsizlik

### 13.1 Joriy Xavfsizlik Choralari

| Chora | Tavsif |
|---|---|
| **Custom Token Auth** | UUID v4 asosida token tizimi |
| **Single Device Policy** | Bitta qurilmadan kirish nazorati |
| **Admin Dekoratorlar** | `@admin_required` — rol tekshiruvi |
| **CORS** | `CORS_ALLOW_ALL_ORIGINS = True` (⚠️ Production uchun qat'iy cheklash kerak) |
| **CSRF** | Ishonchli domenlar ro'yxati |
| **Password Validation** | Django standart validatorlari (4 ta) |
| **File Validation** | Rasm hajmi (5MB) va format tekshiruvi |
| **Self-modification Protection** | Admin o'zini o'zi o'zgartira/o'chira olmaydi |

### 13.2 CORS Konfiguratsiyasi

Ruxsat etilgan domenlar:
- `avtotester.uz`, `api.avtotester.uz`, `mobile.avtotester.uz`
- `autotestmax.uz`, `api.autotestmax.uz`, `backend.autotestmax.uz`
- `admin.avtotester.uz`
- `localhost:5173`, `127.0.0.1:5173`
- `*.trycloudflare.com`

### 13.3 Xavfsizlik Bo'yicha Tavsiyalar

> [!WARNING]
> Quyidagi sozlamalar production muhitida xavfsizlikni yaxshilash uchun o'zgartirilishi kerak:

1. `CORS_ALLOW_ALL_ORIGINS = True` → `False` ga o'zgartirilishi kerak
2. `DEBUG = True` → `False` ga o'zgartirilishi kerak
3. `SECRET_KEY` — `.env` faylda saqlangan, ammo `.env.example` da kuchliroq kalit kerak
4. Bot token — konfiguratsiya faylida hardcoded qilib qo'yilgan
5. SQLite → PostgreSQL ga ko'chirilishi tavsiya qilinadi (production uchun)
6. HTTPS majburiy qilinishi kerak

---

## 14. Deploy va Infrastruktura

### 14.1 Backend Deploy

| Parametr | Qiymat |
|---|---|
| **Server** | VPS (taxminiy) |
| **WSGI** | `config.wsgi.application` |
| **ASGI** | `config.asgi.application` |
| **Static** | `STATIC_ROOT = BASE_DIR / "static"` |
| **Media** | `MEDIA_ROOT = BASE_DIR / "media"` |
| **DB** | SQLite3 (production) |

### 14.2 Frontend Deploy

| Parametr | Qiymat |
|---|---|
| **Build** | `tsc -b && vite build` |
| **Output** | `dist/` papkasi |
| **Env** | `VITE_BACKEND_URL` — backend API manzili |

### 14.3 Bot Deploy

| Parametr | Qiymat |
|---|---|
| **Running** | `python main.py` (asyncio) |
| **Mode** | Long Polling |
| **Config** | `.env` fayldan `BOT_TOKEN` |

### 14.4 Domenlar

| Domen | Maqsad |
|---|---|
| `avtotester.uz` | Asosiy sayt |
| `api.avtotester.uz` | Backend API |
| `mobile.avtotester.uz` | Mobile Web App |
| `admin.avtotester.uz` | Admin panel |
| `autotestmax.uz` | Muqobil domen |

---

## 15. API Endpoint'lar To'liq Ro'yxati

### 15.1 Autentifikatsiya (`/api/auth/`)

| Metod | Endpoint | Auth | Tavsif |
|---|---|---|---|
| POST | `/api/auth/login/` | ❌ | Tizimga kirish |
| POST | `/api/auth/logout/` | ✅ user | Tizimdan chiqish |

### 15.2 Foydalanuvchi API (`/api/`)

| Metod | Endpoint | Auth | Tavsif |
|---|---|---|---|
| GET | `/api/profile/` | ✅ user | Profil ma'lumotlari |
| PUT | `/api/profile/` | ✅ user | Profilni yangilash |
| GET | `/api/themes/` | ✅ user | Mavzular ro'yxati |
| GET | `/api/tickets/` | ✅ user | Biletlar ro'yxati |
| GET | `/api/statistics/` | ✅ user | Foydalanuvchi statistikasi |
| GET | `/api/results/` | ✅ user | Imtihon natijalari (oxirgi 20/50) |
| GET | `/api/history/` | ✅ user | Barcha testlar tarixi (oxirgi 100) |
| GET | `/api/result/{id}/tests/` | ✅ user | Test tafsilotlari |
| GET | `/api/result/{id}/statistics/` | ✅ user | Test statistikasi |

### 15.3 Test Boshlash (`/api/start_tests/`)

| Metod | Endpoint | Auth | Body | Tavsif |
|---|---|---|---|---|
| POST | `/api/start_tests/start_theme/` | ✅ user | `{ theme_id }` | Mavzu testi boshlash |
| POST | `/api/start_tests/start_ticket/` | ✅ user | `{ ticket_id }` | Bilet testi boshlash |
| POST | `/api/start_tests/start_settest/` | ✅ user | `{ count }` | Erkin test boshlash |
| POST | `/api/start_tests/start_exam/` | ✅ user | `{ count: 20 }` | Imtihon boshlash |

### 15.4 Test Yechish (`/api/solve_tests/`)

| Metod | Endpoint | Auth | Body | Tavsif |
|---|---|---|---|---|
| POST | `/api/solve_tests/{sheet_id}/answer/` | ✅ user | `{ variant_id }` | Javob berish |
| POST | `/api/solve_tests/{result_id}/finish/` | ✅ user | — | Testni tugatish |

### 15.5 Admin API (`/api/admin/`)

| Metod | Endpoint | Auth | Tavsif |
|---|---|---|---|
| GET/POST | `/api/admin/user/` | ✅ admin | Ro'yxat / Yaratish |
| GET/PUT/DELETE | `/api/admin/user/{id}/` | ✅ admin | Ko'rish / Yangilash / O'chirish |
| GET/POST | `/api/admin/theme/` | ✅ admin | Ro'yxat / Yaratish |
| GET/PUT/DELETE | `/api/admin/theme/{id}/` | ✅ admin | Ko'rish / Yangilash / O'chirish |
| GET/POST | `/api/admin/ticket/` | ✅ admin | Ro'yxat / Yaratish |
| GET/PUT/DELETE | `/api/admin/ticket/{id}/` | ✅ admin | Ko'rish / Yangilash / O'chirish |
| GET/POST | `/api/admin/test/` | ✅ admin | Ro'yxat / Yaratish |
| GET/PUT/DELETE/PATCH | `/api/admin/test/{id}/` | ✅ admin | Ko'rish / Yangilash / O'chirish / Rasm |
| GET/POST | `/api/admin/test/{test_id}/variant/` | ✅ admin | Variant ro'yxati / Yaratish |
| GET/PUT/DELETE | `/api/admin/test/variant/{id}/` | ✅ admin | Variant ko'rish / Yangilash / O'chirish |
| POST | `/api/admin/test/variant/{id}/true/` | ✅ admin | To'g'ri javobni belgilash |
| GET | `/api/admin/statistics/` | ✅ admin | Umumiy statistika |
| GET/POST | `/api/admin/all_users_stats/` | ✅ admin | Foydalanuvchilar statistikasi |
| GET | `/api/admin/user_statistics/{user_id}/` | ✅ admin | Bitta user statistikasi |

### 15.6 Public API (`/api/public/`)

| Metod | Endpoint | Auth | Tavsif |
|---|---|---|---|
| GET | `/api/public/connection/` | ❌ | Aloqa ma'lumotlari (telegram, instagram, youtube, phone) |
| PUT | `/api/public/connection/` | ✅ admin | Aloqa ma'lumotlarini yangilash |

### 15.7 API Dokumentatsiya

| Metod | Endpoint | Tavsif |
|---|---|---|
| GET | `/` | Swagger UI |
| GET | `/api/schema/` | OpenAPI Schema (JSON/YAML) |
| GET | `/api/redoc/` | ReDoc dokumentatsiya |

---

## 16. Loyiha Fayl Strukturasi

```
avtotester/
├── BackendAutotestmax.uz/          # 🐍 Django Backend
│   ├── manage.py                    # Django CLI
│   ├── requirements.txt             # Python dependencies
│   ├── db.sqlite3                   # Ma'lumotlar bazasi (~60MB)
│   ├── .env                         # Environment sozlamalari
│   ├── .gitignore
│   │
│   ├── config/                      # Django konfiguratsiya
│   │   ├── settings.py              # Asosiy sozlamalar
│   │   ├── urls.py                  # Root URL konfiguratsiyasi
│   │   ├── wsgi.py                  # WSGI deployment
│   │   └── asgi.py                  # ASGI deployment
│   │
│   ├── api/                         # Asosiy API ilovasi
│   │   ├── models.py                # 9 ta model (User, Test, Variant...)
│   │   ├── serializers.py           # DRF serializatorlari
│   │   ├── urls.py                  # API marshrut xaritasi
│   │   ├── enums.py                 # RoleChoices, TestChoices
│   │   ├── decorators.py            # @user_required, @admin_required
│   │   ├── admin.py                 # Django Admin konfiguratsiyasi
│   │   ├── utils.py                 # Yordamchi funksiyalar
│   │   └── views/
│   │       ├── auth_apis.py         # Login/Logout
│   │       ├── user_apis.py         # Foydalanuvchi API
│   │       ├── admin_apis.py        # Admin API
│   │       └── public_apis.py       # Public API
│   │
│   ├── Bot/                         # 🤖 Telegram Bot
│   │   ├── main.py                  # Entry point
│   │   ├── config.py                # Bot konfiguratsiyasi
│   │   ├── handlers.py              # Buyruq handlerlari
│   │   ├── keyboards.py             # Inline keyboard'lar
│   │   ├── messages.py              # Xabar shablonlari
│   │   └── requirements.txt         # Bot dependencies
│   │
│   ├── media/                       # Yuklangan rasm fayllar
│   │   └── images/
│   ├── static/                      # Static fayllar
│   └── staticfiles/                 # Collected static fayllar
│
└── MobileAvtotester.uz/            # ⚛️ React Frontend
    ├── package.json                 # NPM dependencies
    ├── vite.config.ts               # Vite konfiguratsiyasi
    ├── tsconfig.json                # TypeScript konfiguratsiyasi
    ├── index.html                   # HTML entry point
    ├── .env                         # VITE_BACKEND_URL
    └── src/
        ├── App.tsx                  # Root komponent
        ├── main.tsx                 # Entry point
        ├── index.css                # Global stillar
        ├── components/              # Qayta foydalaniladigan komponentlar
        │   ├── Layout/              # Layout (Header, Footer, Layout)
        │   └── Ui/                  # UI komponentlar
        ├── pages/                   # Sahifa komponentlari (25 ta)
        │   ├── Auth/                # Login
        │   ├── Dashboard/           # Asosiy panel + test sahifalari
        │   ├── Admin/               # Admin panel (7 ta sub-komponent)
        │   ├── profile/             # Profil
        │   ├── About/               # Haqida
        │   ├── Home/                # Bosh sahifa
        │   └── Others/              # 404, Connections
        ├── routes/                  # Marshrut konfiguratsiyasi
        └── utils/                   # Yordamchi kutubxonalar
            ├── Backend.tsx          # ServerConnection sinfi
            ├── Admin.tsx            # Admin utillari
            └── latinToCyrillic.tsx  # Konvertor
```

---

## 17. Kelajakdagi Rivojlantirish

### 17.1 Qisqa Muddatli (1-3 oy)

- [ ] SQLite → **PostgreSQL** ga ko'chirish (katta data uchun)
- [ ] **CORS_ALLOW_ALL_ORIGINS** → qat'iy domenlar ro'yxati
- [ ] **DEBUG = False** production'da
- [ ] Bot tokeni `.env` dan olish (hardcoded'ni olib tashlash)
- [ ] **Rate limiting** qo'shish (DDoS himoyasi)
- [ ] **JWT Token** tizimiga o'tish (access + refresh tokens)

### 17.2 O'rta Muddatli (3-6 oy)

- [ ] **Redis** sessiya va cache uchun
- [ ] **Celery** — background task'lar (obuna muddati tekshirish cron)
- [ ] **Push notification** — obuna eslatmalari
- [ ] Test import/export (Excel, CSV)
- [ ] **Foydalanuvchi reytingi** tizimi
- [ ] **Multi-tenancy** — bir nechta avtoschool qo'llab-quvvatlash

### 17.3 Uzoq Muddatli (6-12 oy)

- [ ] **Native mobile app** (React Native)
- [ ] **AI-powered** test tavsiyalari (zaif tomonlarni aniqlash)
- [ ] **Video darsliklar** integratsiyasi
- [ ] **Payment gateway** — onlayn to'lov tizimi (Payme, Click)
- [ ] **Gamification** — badge'lar, streak'lar, leaderboard
- [ ] **Analytics dashboard** — Google Analytics integratsiyasi

---

## 📊 Loyiha Statistikasi

| Parametr | Qiymat |
|---|---|
| **Umumiy modellar** | 9 ta |
| **API endpoint'lar** | 35+ |
| **Frontend sahifalar** | 25 ta |
| **Admin komponentlar** | 7 ta |
| **Bot buyruqlari** | 3 ta |
| **Test turlari** | 4 ta |
| **Foydalanuvchi rollari** | 2 ta |
| **Ma'lumotlar bazasi** | ~60 MB |

---
