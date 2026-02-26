# VetMind Canlıda Deneme Rehberi

Bu rehberle sistemi önce **lokalde prod benzeri** çalıştırır, ardından bir cloud ortama alırsınız.

## 1) Docker ile lokalde ayağa kaldırma (önerilen)

```bash
cd /workspace/vetai/infra
docker compose up -d --build
```

Kontrol:

```bash
docker compose ps
curl http://localhost:8000/api/v1/health
```

Beklenen çıktı:

```json
{"status":"ok"}
```

## 2) Veritabanı şemasını uygulama

```bash
docker compose exec -T db psql -U vetai -d vetai < ../docs/database_schema.sql
```

## 3) API endpoint’ini canlı test etme

```bash
curl -X POST http://localhost:8000/api/v1/ai/clinical-assistant \
  -H 'Content-Type: application/json' \
  -d '{
    "species": "dog",
    "breed": "Golden Retriever",
    "age_years": 5,
    "sex": "male",
    "neutered": true,
    "symptoms": ["kusma", "ishal"],
    "physical_exam": ["dehidratasyon"],
    "blood_parameters": {"wbc": 16.2},
    "imaging_findings": ["hafif gastrik distansiyon"]
  }'
```

## 4) Production (internetten erişilebilir) hızlı yayın

Aşağıdaki bileşenler yeterlidir:
- 1 VM (2 vCPU / 4 GB RAM başlangıç)
- Docker + Docker Compose
- Nginx reverse proxy
- SSL (Let’s Encrypt)

Yüksek seviyeli adımlar:
1. Repo’yu sunucuya çekin.
2. `infra/docker-compose.yml` ile `docker compose up -d --build` çalıştırın.
3. Nginx ile `https://api.<domain>` -> `http://127.0.0.1:8000` yönlendirmesi yapın.
4. Certbot ile SSL alın.
5. Güvenlik gruplarında yalnızca `80/443` açık bırakın (`5432` dışarı kapalı).

## 5) Minimum production checklist

- `JWT_SECRET` güçlü ve gizli bir değer olmalı.
- DB şifreleri `.env` ile yönetilmeli.
- Gecelik yedekleme (pg_dump + object storage) aktif olmalı.
- Audit log rotasyonu tanımlanmalı.
- Uptime monitor (`/api/v1/health`) eklenmeli.

## 6) Demo URL hazırlığı (müşteriye gösterim)

- Subdomain: `demo.vetmind.ai`
- Basic auth (demo için)
- Maskelenmiş sentetik hasta verisi
- Kayıtlı örnek promptlar

> Not: Mevcut kod iskelet seviyesinde; JWT/RBAC, gerçek OpenAI entegrasyonu, RAG ve frontend modülleri eklenerek üretim olgunluğu tamamlanmalıdır.
