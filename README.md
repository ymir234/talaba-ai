# Talaba-AI - AI Powered Education Platform

Zamonaviy AI asosli ta'lim platformasi talabalar, o'qituvchilar va abituriyentlar uchun.

## 🚀 Xususiyatlar

### 👨‍🎓 Talabalar uchun
- **Mustaqil ishlar**: PDF, PPT, Word fayllar bilan ishlash
- **AI yordamida uy vazifalari**: Bosqichma-bosqich yechim
- **Test generatsiya**: Mavzular bo'yicha avtomatik testlar
- **Audio/video materiallar**: Internetdan qidiruv natijalari
- **AI GPT maslahatchi**: Shaxsiylashtirilgan tavsiyalar

### 👨‍🏫 O'qituvchilar uchun
- **Raqamli davtar**: Baholar va yo'qlama
- **Talaba progress monitoring**: Analytics va hisobotlar
- **Avtomatik test tuzish**: Fan va mavzu bo'yicha
- **Guruh boshqaruvi**: Student management

### 🎯 Abiturentlar uchun
- **DTM testlari**: Maxsus test tizimi
- **Fan testlari**: Qiyinlik darajasi bilan
- **Kitob kutubxonasi**: Elektron kitoblar
- **Universitetlar guide**: O'qish joylari haqida ma'lumot

### 🤖 AI Tizimi
- **Shaxsiylashtirilgan chat**: Har bir foydalanuvchi uchun
- **Profil tahlili**: Qiziqishlar va qobiliyatlar asosida
- **Karyera tavsiyalari**: Bo'lajak yo'nalishlar
- **O'xshash talabalar**: Recommendation tizimi

## 🛠️ Texnologiyalar

### Frontend
- **Vue.js 3** - Zamonaviy JavaScript framework
- **Vite** - Tez development server
- **Pinia** - State management
- **Vue Router** - Navigation
- **Axios** - HTTP client
- **SCSS** - Advanced CSS preprocessing
- **Lucide Icons** - Modern icon library

### Backend
- **Python 3.13+** - Zamonaviy Python
- **FastAPI** - High-performance API framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation
- **JWT** - Authentication
- **SQLAlchemy** - ORM (future use)
- **Redis** - Cache va sessions (future use)

### AI/ML
- **OpenAI GPT** - AI chat service
- **Scikit-learn** - Machine learning (future use)
- **NLTK/Spacy** - Natural language processing

## 📦 O'rnatish

### Talablar
- Python 3.13+
- Node.js 18+
- npm yoki yarn

### Backend sozlash

```bash
# Backend papkasiga o'ting
cd talaba-ai/backend

# Virtual environment yarating
python -m venv venv

# Virtual environmentni faollashtiring
# Linux/Mac:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# Dependencies o'rnating
pip install -r requirements.txt

# Environment variables ni sozlang
cp .env.example .env
# .env faylini o'zingizga mos ravishda o'zgartiring

# Backend serverni ishga tushiring
python start.py
# yoki
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

### Frontend sozlash

```bash
# Frontend papkasiga o'ting
cd talaba-ai/frontend

# Dependencies o'rnating
npm install

# Development serverni ishga tushiring
npm run dev

# Production build yaratish
npm run build
```

## 🚀 Ishga tushirish

1. **Backend**:
   ```bash
   cd talaba-ai/backend
   python start.py
   ```
   Server: http://localhost:5000
   API Docs: http://localhost:5000/api/docs

2. **Frontend**:
   ```bash
   cd talaba-ai/frontend
   npm run dev
   ```
   Sayt: http://localhost:3000

3. **Demo foydalanuvchi**:
   - Email: student@example.com
   - Parol: istalgan (demo uchun)

## 🎨 Dizayn Tizimi

### Temalar
- **Day Mode**: Sariq + Oq (kun rejimi)
- **Night Mode**: Sariq + Qora (tun rejimi)

### Ranglar
- **Primary**: #FBBF24 (Sariq)
- **Primary Dark**: #B45309
- **Success**: #22C55E
- **Warning**: #F97316
- **Error**: #EF4444

### Komponentlar
- Zamonaviy minimalistik dizayn
- Responsive (mobil, tablet, desktop)
- Accessibility (WCAG AA)
- Hover animatsiyalari
- Loading states
- Notification tizimi

## 📂 Struktur

```
talaba-ai/
├── frontend/               # Vue.js 3 Frontend
│   ├── src/
│   │   ├── components/     # Reusable komponentlar
│   │   ├── views/          # Sahifa komponentlar
│   │   ├── stores/         # Pinia stores
│   │   ├── utils/          # Utilities
│   │   ├── router/         # Vue Router
│   │   └── style.css       # Global styles
│   ├── package.json
│   ├── vite.config.js
│   └── .env
├── backend/               # Python 3.13+ Backend
│   ├── main.py            # FastAPI application
│   ├── requirements.txt   # Python dependencies
│   ├── start.py           # Startup script
│   └── .env.example       # Environment template
└── README.md
```

## 🔧 API Endpoints

### Health
- `GET /api/health` - API holati

### User
- `POST /api/users/profile` - Profil yaratish
- `GET /api/users/profile/{id}` - Profil olish
- `PUT /api/users/profile/{id}` - Profil yangilash

### Materials
- `GET /api/materials` - O'quv materiallari ro'yxati
- `POST /api/materials/generate` - AI yordamida material yaratish

### Tests
- `POST /api/tests/generate` - Test yaratish
- `POST /api/tests/submit` - Test javoblarini yuborish

### AI Chat
- `POST /api/ai/chat` - AI bilan suhbat

### Analytics
- `GET /api/analytics/{user_id}` - Foydalanuvchi tahlillari

## 🧪 Testing

```bash
# Backend test
cd backend
pytest

# Frontend test
cd frontend
npm run test
```

## 📝 Development

### Code Style
- **Python**: Black formatter, isort, mypy
- **JavaScript**: ESLint, Prettier
- **CSS**: SCSS, BEM metodologiyasi

### Git Workflow
1. Feature branch yarating
2. O'zgarishlarni qiling
3. Test qiling
4. Pull Request yuboring

## 🚢 Deployment

### Production Environment
1. Environment variables sozlang
2. Database (PostgreSQL) sozlang
3. Redis cache sozlang
4. SSL sertifikati o'rnating
5. Reverse proxy (Nginx) sozlang

### Docker ( будущая функция)
```bash
docker-compose up -d
```

## 🤝 Hissa qo'shish

1. Fork qiling
2. Feature branch yarating (`git checkout -b feature/amazing-feature`)
3. Commit qiling (`git commit -m 'Add amazing feature'`)
4. Push qiling (`git push origin feature/amazing-feature`)
5. Pull Request oching

## 📄 License

MIT License - batafsil ma'lumot uchun LICENSE faylini ko'ring.

## 📞 Yordam

- **Issues**: GitHub Issues
- **Email**: support@talaba-ai.uz
- **Documentation**: [docs.talaba-ai.uz](https://docs.talaba-ai.uz)

---

**Talaba-AI** - AI bilan ta'limni soddalashtirish 🚀