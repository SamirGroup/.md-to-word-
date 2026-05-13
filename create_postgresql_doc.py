from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Title
title = doc.add_heading('AvtoTester Platformasi - PostgreSQL Versiyasi', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph('Loyiha nomi: AvtoTester.uz')
doc.add_paragraph('Versiya: 3.2.0 (PostgreSQL)')
doc.add_paragraph('Sana: 2026-05-13')
doc.add_paragraph('')

# 1. Loyiha Umumiy Ma'lumoti
doc.add_heading('1. Loyiha Umumiy Ma\'lumoti', level=1)
doc.add_paragraph('Maqsad: Avtomobil haydash guvohnomasi imtihoniga tayyorgarlik ko\'rish uchun mo\'ljallangan to\'liq xususiyatli onlayn test platformasi.')
doc.add_paragraph('Maqsadli auditoriya: Talabalar (STUDENT), Adminlar (ADMIN)')
doc.add_paragraph('Asosiy funksiyalar: Mavzu bo\'yicha test, Bilet bo\'yicha test, Erkin test, Imtihon rejimi, Foydalanuvchi natijalari, Telegram Mini App')

# 2. Texnologik Stek
doc.add_heading('2. Texnologik Stek', level=1)
doc.add_heading('Backend', level=2)
doc.add_paragraph('• Python 3.11+')
doc.add_paragraph('• Django 5.2.7')
doc.add_paragraph('• Django REST Framework 3.16.1')
doc.add_paragraph('• PostgreSQL (asosiy ma\'lumotlar bazasi)')
doc.add_paragraph('• psycopg2 (PostgreSQL adapter)')
doc.add_paragraph('• drf-spectacular 0.29.0')

doc.add_heading('Telegram Bot', level=2)
doc.add_paragraph('• aiogram 3.7')
doc.add_paragraph('• aiohttp')

doc.add_heading('Frontend', level=2)
doc.add_paragraph('• React 19.1.1')
doc.add_paragraph('• TypeScript 5.9.3')
doc.add_paragraph('• Vite 7.1.7')
doc.add_paragraph('• TailwindCSS 4.1.16')

# 3. PostgreSQL Ma'lumotlar Bazasi Sxemasi
doc.add_heading('3. PostgreSQL Ma\'lumotlar Bazasi Sxemasi', level=1)

doc.add_heading('3.1 Users jadvali', level=2)
doc.add_paragraph('''
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(150) UNIQUE NOT NULL,
    password VARCHAR(128) NOT NULL,
    full_name VARCHAR(255),
    role VARCHAR(20) DEFAULT 'STUDENT',
    ruxsat BOOLEAN DEFAULT TRUE,
    photo_url VARCHAR(500),
    activated_at TIMESTAMP,
    is_staff BOOLEAN DEFAULT FALSE,
    is_superuser BOOLEAN DEFAULT FALSE,
    is_active BOOLEAN DEFAULT TRUE,
    date_joined TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
);
''')

doc.add_heading('3.2 Themes jadvali', level=2)
doc.add_paragraph('''
CREATE TABLE themes (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);
''')

doc.add_heading('3.3 Tickets jadvali', level=2)
doc.add_paragraph('''
CREATE TABLE tickets (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);
''')

doc.add_heading('3.4 Tests jadvali', level=2)
doc.add_paragraph('''
CREATE TABLE tests (
    id SERIAL PRIMARY KEY,
    value TEXT NOT NULL,
    correct_answer_id INTEGER,
    image VARCHAR(500),
    active BOOLEAN DEFAULT FALSE,
    theme_id INTEGER REFERENCES themes(id),
    ticket_id INTEGER NOT NULL REFERENCES tickets(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
''')

doc.add_heading('3.5 Variants jadvali', level=2)
doc.add_paragraph('''
CREATE TABLE variants (
    id SERIAL PRIMARY KEY,
    value TEXT NOT NULL,
    test_id INTEGER NOT NULL REFERENCES tests(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
''')

doc.add_heading('3.6 Results jadvali', level=2)
doc.add_paragraph('''
CREATE TABLE results (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    description TEXT,
    test_length INTEGER,
    true_answers INTEGER DEFAULT 0,
    incorrect_answers INTEGER DEFAULT 0,
    test_type VARCHAR(20),
    finished BOOLEAN DEFAULT FALSE,
    start_time TIMESTAMP,
    end_time TIMESTAMP
);
''')

doc.add_heading('3.7 TestSheets jadvali', level=2)
doc.add_paragraph('''
CREATE TABLE test_sheets (
    id SERIAL PRIMARY KEY,
    result_id INTEGER NOT NULL REFERENCES results(id) ON DELETE CASCADE,
    test_id INTEGER NOT NULL REFERENCES tests(id),
    variant_orders JSONB,
    current_answer_id INTEGER,
    selected BOOLEAN DEFAULT FALSE,
    successful BOOLEAN,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
''')

doc.add_heading('3.8 UserSessions jadvali', level=2)
doc.add_paragraph('''
CREATE TABLE user_sessions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER UNIQUE NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token UUID UNIQUE NOT NULL,
    device_info VARCHAR(500),
    ip_address VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
''')

doc.add_heading('3.9 Data jadvali', level=2)
doc.add_paragraph('''
CREATE TABLE data (
    id SERIAL PRIMARY KEY,
    key VARCHAR(255) UNIQUE NOT NULL,
    value TEXT NOT NULL
);
''')

# 4. Indexlar
doc.add_heading('4. Indexlar', level=1)
doc.add_paragraph('''
-- User index
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_users_role ON users(role);

-- Test index
CREATE INDEX idx_tests_ticket_id ON tests(ticket_id);
CREATE INDEX idx_tests_theme_id ON tests(theme_id);
CREATE INDEX idx_tests_active ON tests(active);

-- Variant index
CREATE INDEX idx_variants_test_id ON variants(test_id);

-- Result index
CREATE INDEX idx_results_user_id ON results(user_id);
CREATE INDEX idx_results_test_type ON results(test_type);
CREATE INDEX idx_results_finished ON results(finished);

-- TestSheet index
CREATE INDEX idx_test_sheets_result_id ON test_sheets(result_id);
CREATE INDEX idx_test_sheets_test_id ON test_sheets(test_id);

-- Session index
CREATE INDEX idx_user_sessions_token ON user_sessions(token);
''')

# 5. Django settings.py konfiguratsiya
doc.add_heading('5. Django Konfiguratsiya', level=1)
doc.add_paragraph('''
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'avtotester',
        'USER': 'postgres',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
''')

# 6. Deploy
doc.add_heading('6. Deploy va Infrastruktura', level=1)
doc.add_heading('PostgreSQL Deploy', level=2)
doc.add_paragraph('• Option 1: PostgreSQL local server')
doc.add_paragraph('• Option 2: Cloud PostgreSQL (Supabase, Neon, AWS RDS)')
doc.add_paragraph('• Option 3: Docker container')
doc.add_paragraph('• Port: 5432')
doc.add_paragraph('• Authentication: md5 yoki scram-sha-256')

doc.add_heading('PostgreSQL Kengaytmalar', level=2)
doc.add_paragraph('• pg_trgm - text search uchun')
doc.add_paragraph('• uuid-ossp - UUID generation uchun')
doc.add_paragraph('• btree_gin - JSONB index uchun')

doc.save('AvtoTester_PostgreSQL.docx')
print("PostgreSQL hujjati yaratildi: AvtoTester_PostgreSQL.docx")