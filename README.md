# VetMind — Veteriner Klinik Yapay Zeka Asistanı

Production-ready SaaS mimarisi için başlangıç paketi:
- FastAPI tabanlı modüler backend
- PostgreSQL çoklu şema veri modeli (core/clinical/audit)
- Rol bazlı erişim (Admin, Veteriner, Tekniker, Klinik Yöneticisi)
- Prompt engineering şablonları
- API kapsam listesi + örnek structured JSON
- UI wireframe dokümantasyonu

## Marka İsim Önerileri
- **VetMind** (önerilen)
- Clinivet AI
- PawAssist
- VetIQ
- Medipaw

## Mimari (Özet)
- **Frontend:** Next.js + Tailwind + dark mode
- **Backend:** FastAPI + JWT + RBAC
- **DB:** PostgreSQL, hasta verisi için `clinical` şeması, denetim için `audit`
- **AI Katmanı:** OpenAI API + RAG + prompt safety katmanı

## Dizinler
- `backend/`: FastAPI servis iskeleti
- `docs/database_schema.sql`: Üretim odaklı başlangıç SQL şeması
- `docs/api_endpoints.md`: V1 endpoint kataloğu
- `prompts/clinical_assistant_prompt.md`: Prompt engineering yapısı
- `docs/sample_json_response.json`: Structured yanıt örneği
- `docs/ui_wireframe.md`: Arayüz yerleşim açıklaması
- `docs/canlida_deneme.md`: Canlıya alma ve demo rehberi

## Hızlı Başlangıç (Docker)
```bash
cd infra
docker compose up -d --build
curl http://localhost:8000/api/v1/health
```

## Backend Local Çalıştırma
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Güvenlik ve Uyumluluk Notları
- KVKK: sahip adı `encrypted_owner_name` alanında şifreli tutulur.
- Audit log: tüm kritik aksiyonlar `audit.event_logs` tablosuna yazılır.
- Klinik verinin model eğitimi için kullanılmaması policy olarak zorunludur.
- TLS/SSL reverse proxy (örn. Nginx + managed certificates) ile zorunlu kılınmalıdır.
