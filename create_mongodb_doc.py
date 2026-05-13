from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Title
title = doc.add_heading('AvtoTester Platformasi - MongoDB Versiyasi', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph('Loyiha nomi: AvtoTester.uz')
doc.add_paragraph('Versiya: 3.2.0 (MongoDB)')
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
doc.add_paragraph('• Django 5.2.7 (NoSQL uchun mongoengine yoki Djongo)')
doc.add_paragraph('• Django REST Framework 3.16.1')
doc.add_paragraph('• MongoDB (asosiy ma\'lumotlar bazasi)')
doc.add_paragraph('• drf-spectacular 0.29.0')
doc.add_paragraph('• Pillow 12.0.0')

doc.add_heading('Telegram Bot', level=2)
doc.add_paragraph('• aiogram 3.7')
doc.add_paragraph('• aiohttp')

doc.add_heading('Frontend', level=2)
doc.add_paragraph('• React 19.1.1')
doc.add_paragraph('• TypeScript 5.9.3')
doc.add_paragraph('• Vite 7.1.7')
doc.add_paragraph('• TailwindCSS 4.1.16')

# 3. MongoDB Ma'lumotlar Bazasi Sxemasi
doc.add_heading('3. MongoDB Ma\'lumotlar Bazasi Sxemasi', level=1)

doc.add_heading('3.1 User Collection', level=2)
doc.add_paragraph('''
{
    "_id": ObjectId,
    "username": String (unique),
    "password": String (hashed),
    "full_name": String,
    "role": String ("ADMIN" | "STUDENT"),
    "ruxsat": Boolean,
    "photo_url": String (nullable),
    "activated_at": DateTime,
    "is_staff": Boolean,
    "is_superuser": Boolean,
    "is_active": Boolean,
    "date_joined": DateTime,
    "last_login": DateTime
}
''')

doc.add_heading('3.2 Theme Collection', level=2)
doc.add_paragraph('''
{
    "_id": ObjectId,
    "name": String
}
''')

doc.add_heading('3.3 Ticket Collection', level=2)
doc.add_paragraph('''
{
    "_id": ObjectId,
    "name": String
}
''')

doc.add_heading('3.4 Test Collection', level=2)
doc.add_paragraph('''
{
    "_id": ObjectId,
    "value": String (savol matni),
    "correct_answer_id": ObjectId (nullable),
    "image": String (nullable),
    "active": Boolean,
    "theme_id": ObjectId (nullable),
    "ticket_id": ObjectId,
    "created_at": DateTime,
    "variants": [
        {
            "_id": ObjectId,
            "value": String,
            "created_at": DateTime
        }
    ]
}
''')

doc.add_heading('3.5 Result Collection', level=2)
doc.add_paragraph('''
{
    "_id": ObjectId,
    "user_id": ObjectId,
    "description": String,
    "test_length": Number,
    "true_answers": Number,
    "incorrect_answers": Number,
    "test_type": String ("THEME"|"EXAM"|"TICKET"|"SETTEST"),
    "finished": Boolean,
    "start_time": DateTime,
    "end_time": DateTime (nullable),
    "test_sheets": [
        {
            "_id": ObjectId,
            "test_id": ObjectId,
            "variant_orders": Array,
            "current_answer_id": ObjectId (nullable),
            "selected": Boolean,
            "successful": Boolean (nullable),
            "created_at": DateTime
        }
    ]
}
''')

doc.add_heading('3.6 UserSession Collection', level=2)
doc.add_paragraph('''
{
    "_id": ObjectId,
    "user_id": ObjectId (unique),
    "token": UUID/String,
    "device_info": String (nullable),
    "ip_address": String (nullable),
    "created_at": DateTime,
    "updated_at": DateTime
}
''')

doc.add_heading('3.7 Data Collection', level=2)
doc.add_paragraph('''
{
    "_id": ObjectId,
    "key": String (unique),
    "value": String
}
''')

# 4. Arxitektura
doc.add_heading('4. Tizim Arxitekturasi', level=1)
doc.add_paragraph('MongoDB ishlaydi: Docker container yoki Atlas Cloud')
doc.add_paragraph('Backend: Django + mongoengine/Djongo')
doc.add_paragraph('Connection String: mongodb://localhost:27017/avtotester yoki Atlas URI')

# 5. Avantajlari va Kamchiliklari
doc.add_heading('5. MongoDB Avantajlari', level=1)
doc.add_paragraph('• Tez rivojlantirish va prototyping')
doc.add_paragraph('• Flexible schema - o\'zgaruvchan ma\'lumotlar tuzilmasi')
doc.add_paragraph('• JSON bilan to\'liq muvofiqlik')
doc.add_paragraph('• Katta hajmdagi ma\'lumotlar bilan ishlash')
doc.add_paragraph('• Horizontal scaling (sharding)')
doc.add_paragraph('• Embedded documents - JOIN larni kamaytiradi')

doc.add_heading('6. MongoDB Kamchiliklari', level=1)
doc.add_paragraph('• ACID transactionlar cheklangan (versiyaga bog\'liq)')
doc.add_paragraph('• Murakkab querylar uchun murakkabroq yozish')
doc.add_paragraph('• Referential integrity avtomatik tekshirilmaydi')
doc.add_paragraph('• Katta update operatsiyalarida performance pasayishi mumkin')

# 7. Deploy
doc.add_heading('7. Deploy va Infrastruktura', level=1)
doc.add_heading('MongoDB Deploy', level=2)
doc.add_paragraph('• Option 1: MongoDB Atlas (Cloud)')
doc.add_paragraph('• Option 2: Docker container')
doc.add_paragraph('• Option 3: VPS da local MongoDB')
doc.add_paragraph('• Port: 27017')
doc.add_paragraph('• Authentication: SCRAM-SHA-256')

doc.save('AvtoTester_MongoDB.docx')
print("MongoDB hujjati yaratildi: AvtoTester_MongoDB.docx")