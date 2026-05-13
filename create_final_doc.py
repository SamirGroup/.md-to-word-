from docx import Document
from docx.shared import Pt, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# Title
title = doc.add_heading("AvtoTester Platformasi - MongoDB vs PostgreSQL Tahlili", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph("Loyiha nomi: AvtoTester.uz")
doc.add_paragraph("Versiya: 3.2.0")
doc.add_paragraph("Sana: 2026-05-13")
doc.add_paragraph("")

# Add diagrams image
doc.add_heading("Diagrammalar", level=1)
doc.add_picture("AvtoTester_Diagrams.png", width=Cm(16))
last_paragraph = doc.paragraphs[-1]
last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_heading("1. Kirish", level=1)
doc.add_paragraph("""Ushbu hujjat AvtoTester platformasining ikkita malumotlar bazasi yechimini - MongoDB va PostgreSQL - ni chuqur tahlil qiladi va har birining avzalliklari, kamchiliklari va mos keladigan holatlarini tavsiflaydi.

AvtoTester - bu avtomobil haydash guvohnomasi imtihoniga tayyorgarlik platformasi bolib, quyidagi asosiy komponentlardan iborat:
- Django REST API (Backend)
- React + TypeScript (Frontend)
- aiogram (Telegram Bot)
- SQLite3 (joriy - MySQL/PostgreSQL ga otish rejalashtirilgan)
""")

doc.add_heading("2. Database Schema Tahlili", level=1)

doc.add_paragraph("PostgreSQL (Relational):", style="Heading 3")
doc.add_paragraph("""- Har bir entitet alohida jadval
- Foreign Key orqali boglanishlar
- Normalizatsiya (1NF, 2NF, 3NF)
- Indexlar orqali tezlashtirish
- ACID transactions toliq qollab-quvvatlanadi
- Misol: Users, Themes, Tickets, Tests, Variants, Results, TestSheets, UserSessions, Data
""")

doc.add_paragraph("MongoDB (Document-Oriented):", style="Heading 3")
doc.add_paragraph("""- Tests collection ichida Variants massiv (embedded)
- Results collection ichida TestSheets massiv (embedded)  
- Flexible schema - har bir document oz schema ga ega
- JOIN lar orniga $lookup operatori
- Misol: 
  - tests: { value, variants: [...], correct_answer_id, theme_id, ticket_id }
  - results: { user_id, test_sheets: [...], test_type, finished }
""")

doc.add_heading("3. Performance Tahlili", level=1)

doc.add_paragraph("MongoDB:", style="Heading 3")
doc.add_paragraph("""AVZALLIKLARI:
- Katta hajmdagi yozuvlarni tez yozish va oqish (sharding tufayli)
- Embedded documents orqali bir nechta jadvallarni bitta document da saqlash imkoniyati
- Tez iteratsiya va prototyping uchun mos
- Read/Write operatsiyalarida yuqori tezlik

KAMCHILIKLARI:
- JOIN operatsiyalari murakkab va sekin
- Aggregation pipeline murakkab querylar uchun koproq resurs talab qiladi
- Indexlar xotirani kop ishlatadi
""")

doc.add_paragraph("PostgreSQL:", style="Heading 3")
doc.add_paragraph("""AVZALLIKLARI:
- Optimizator querylarni avtomatik optimal usulda bajaradi
- Indexlar samarali (B-tree, GIN, GiST)
- JOIN operatsiyalari tez va samarali
- Window functions va CTE bilan murakkab analitika

KAMCHILIKLARI:
- Katta hajmdagi yozuvlarni yozishda lock contention
- Schema ozgartirish uchun migration kerak
- Horizontal scaling murakkab
""")

doc.add_heading("4. User State Machine (Foydalanuvchi Holatlari)", level=1)
doc.add_paragraph("""Foydalanuvchi quyidagi holatlardan otadi:

1. NEW_USER - Yangi royxatdan otgan foydalanuvchi
2. WAITING_ACTIVATION - Obuna sotib olgan, lekin hali faollashtirilmagan
3. ACTIVE - Obunasi faol
4. SUBSCRIPTION_EXPIRED - Obuna muddati tugagan
5. DEVICE_CONFLICT - Boshqa qurilmadan kirishga urinish
6. LOGGED_IN - Tizimga kirgan
7. LOGGED_OUT - Tizimdan chiqqan
8. BLOCKED - Admin tomonidan bloklangan

Holatlar ortasidagi otishlar:
- Login + valid obuna -> LOGGED_IN
- Obuna muddati tugashi -> SUBSCRIPTION_EXPIRED
- Boshqa qurilmada kirish -> DEVICE_CONFLICT
- Admin block -> BLOCKED
""")

doc.add_heading("5. Test State Machine (Test Holatlari)", level=1)
doc.add_paragraph("""Test quyidagi holatlardan otadi:

1. NOT_STARTED - Test boshlanmagan
2. IN_PROGRESS - Test davom etmoqda
3. ANSWERED - Javob berilgan (har bir savol uchun)
4. FINISHED - Test tugatilgan
5. EXAM_FAILED_3_ERRORS - Imtihon: 3 ta xato qilindi
6. EXAM_FAILED_TIMEOUT - Imtihon: 20 daqiqa vaqt tugadi
7. EXAM_PASSED - Imtihon otdi (18+ togri javob)
8. ARCHIVED - Arxivlangan

Test turlari:
- THEME - Mavzu boyicha test
- TICKET - Bilet boyicha test  
- SETTEST - Erkin test
- EXAM - Imtihon rejimi (20 savol, 20 daqiqa, max 3 xato)
""")

doc.add_heading("6. Scalability (Kengaytirish)", level=1)

doc.add_paragraph("MongoDB:", style="Heading 3")
doc.add_paragraph("- Horizontal scaling oson - sharding orqali")
doc.add_paragraph("- Katta malumotlar bazalarini bir nechta serverlarga tarqatish mumkin")
doc.add_paragraph("- Auto-sharding - avtomatik malumotlar taqsimoti")
doc.add_paragraph("- Replica sets - yuqori muvofiqlik va failover")

doc.add_paragraph("PostgreSQL:", style="Heading 3")
doc.add_paragraph("- Vertical scaling odatda yetarli")
doc.add_paragraph("- Horizontal scaling uchun maxsus tools kerak (Citus, PgPool)")
doc.add_paragraph("- Partitioning orqali katta jadvallarni boshqarish mumkin")
doc.add_paragraph("- Streaming replication - read replicas")

doc.add_heading("7. ACID Compliance", level=1)

table = doc.add_table(rows=4, cols=3)
table.style = "Table Grid"
hdr_cells = table.rows[0].cells
hdr_cells[0].text = "Xususiyat"
hdr_cells[1].text = "MongoDB"
hdr_cells[2].text = "PostgreSQL"

row1 = table.rows[1].cells
row1[0].text = "Atomicity"
row1[1].text = "Yes (documents)"
row1[2].text = "Yes (transactions)"

row2 = table.rows[2].cells
row2[0].text = "Consistency"
row2[1].text = "Yes (validations)"
row2[2].text = "Yes (constraints)"

row3 = table.rows[3].cells
row3[0].text = "Isolation"
row3[1].text = "Yes (multi-document ACID 4.0+)"
row3[2].text = "Yes (MVCC)"

doc.add_paragraph("")
doc.add_paragraph("PostgreSQL toliq ACID compliancega ega, MongoDB 4.0+ dan boshlab multi-document transactionsni qollab-quvvatlaydi.")

doc.add_heading("8. Xavfsizlik", level=1)

table2 = doc.add_table(rows=5, cols=3)
table2.style = "Table Grid"
hdr_cells2 = table2.rows[0].cells
hdr_cells2[0].text = "Xususiyat"
hdr_cells2[1].text = "MongoDB"
hdr_cells2[2].text = "PostgreSQL"

props = [
    ("Authentication", "SCRAM-SHA-256, x509", "md5, scram-sha-256, LDAP"),
    ("Encryption", "TLS/SSL, at-rest", "TLS/SSL, at-rest (pgcrypto)"),
    ("Access Control", "Role-based", "RBAC, row-level security"),
    ("Auditing", "Atlas audit logs", "pg_audit extension"),
]

for i, (prop, mongo, pg) in enumerate(props):
    row = table2.rows[i+1].cells
    row[0].text = prop
    row[1].text = mongo
    row[2].text = pg

doc.add_heading("9. Development Experience", level=1)

doc.add_paragraph("MongoDB + Django:", style="Heading 3")
doc.add_paragraph("- Djongo yoki mongoengine kerak")
doc.add_paragraph("- Django ORM qollab-quvvatlashi cheklangan")
doc.add_paragraph("- Kopchilik Django kutubxonalari ishlashi mumkin emas")

doc.add_paragraph("PostgreSQL + Django:", style="Heading 3")
doc.add_paragraph("- Toliq Django ORM qollab-quvvatlashi")
doc.add_paragraph("- Barcha Django kutubxonalari ishlaydi")
doc.add_paragraph("- Migration tizimi avtomatik ishlaydi")
doc.add_paragraph("- Kopchilik hosting provayderlari PostgreSQL ni qollab-quvvatlaydi")

doc.add_heading("10. AvtoTester uchun Tavsiya", level=1)
doc.add_paragraph("""AvtoTester platformasi uchun PostgreSQL ni tavsiya qilaman. Quyidagi sabablarga kora:

1. JORIY ARXITEKTURA: loyiha allaqachon Django ORM asosida qurilgan va SQLite ishlatilmoqda. PostgreSQL ga otish eng kam kod ozgartirishni talab qiladi.

2. MALUMOTLAR HAJMI: ~60MB malumotlar bazasi katta emas, horizontal scaling kerak emas.

3. QUYIDAGI XUSUSIYATLAR PostgreSQL DA YAXSHIROQ ISHLAYDI:
   - Foreign key constraints - malumotlar integritati
   - JOIN queries - testSheet va Test, Result va User boglanishlari
   - ACID transactions - toliq malumotlar xavfsizligi
   - JSONB - variant_orders kabi JSON malumotlarni saqlash

4. EKOTSTEM: Django, DRF, va kopchilik Python kutubxonalari PostgreSQL bilan eng yaxshi ishlaydi.

5. XAVFSIZLIK: PostgreSQL ning row-level security va audit extensionsi.

6. HOSILDORLIK: Complex querylar, aggregatsiyalar va analytical queries PostgreSQL da samaraliroq.

MongoDB ni faqat quyidagi holatlarda korib chiqish mumkin:
- Agarda platforma juda tez osishi kutilsa (millionlab foydalanuvchilar)
- Agarda malumotlar tuzilishi tez-tez ozgaradigan bolsa
- Agarda document-oriented storage aniq talab bolsa
""")

doc.add_heading("11. Xulosa", level=1)

table3 = doc.add_table(rows=7, cols=4)
table3.style = "Table Grid"
hdr_cells3 = table3.rows[0].cells
hdr_cells3[0].text = "Mezon"
hdr_cells3[1].text = "MongoDB"
hdr_cells3[2].text = "PostgreSQL"
hdr_cells3[3].text = "AvtoTester uchun"

criteria = [
    ("Django integratsiyasi", "No", "Yes", "PostgreSQL"),
    ("Schema moslashuvchanlik", "Yes", "No", "PostgreSQL (JSONB yetarli)"),
    ("JOIN samaradorligi", "No", "Yes", "PostgreSQL"),
    ("ACID compliance", "Yes (4.0+)", "Yes", "PostgreSQL"),
    ("Horizontal scaling", "Yes", "Partial", "PostgreSQL yetarli"),
    ("Umumiy ball", "7/10", "9/10", "PostgreSQL"),
]

for i, (criterion, mongo, pg, winner) in enumerate(criteria):
    row = table3.rows[i+1].cells
    row[0].text = criterion
    row[1].text = mongo
    row[2].text = pg
    row[3].text = winner

doc.add_paragraph("")
doc.add_paragraph("YAKUNIY QAROR: AvtoTester uchun PostgreSQL - eng optimal yechim")

doc.save("AvtoTester_Tahlil.docx")
print("Tahlil hujjati yangilandi: AvtoTester_Tahlil.docx")