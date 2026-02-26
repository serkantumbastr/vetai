# API Endpoint List (v1)

## Auth & Access
- `POST /api/v1/auth/login`
- `POST /api/v1/auth/refresh`
- `POST /api/v1/auth/logout`
- `GET /api/v1/auth/me`

## Dashboard
- `GET /api/v1/dashboard/metrics`

## AI Clinical Assistant
- `POST /api/v1/ai/clinical-assistant`
- `POST /api/v1/ai/owner-summary`
- `POST /api/v1/ai/red-flag-evaluate`
- `POST /api/v1/ai/literature/summarize`

## Patients
- `GET /api/v1/patients`
- `POST /api/v1/patients`
- `GET /api/v1/patients/{patientId}`
- `PATCH /api/v1/patients/{patientId}`
- `GET /api/v1/patients/{patientId}/history-analysis`
- `GET /api/v1/patients/{patientId}/obesity-risk`

## Visits & Lab
- `POST /api/v1/visits`
- `GET /api/v1/visits/{visitId}`
- `POST /api/v1/labs/analyze`
- `GET /api/v1/labs/trends/{patientId}`

## Literature
- `POST /api/v1/literature/upload`
- `GET /api/v1/literature/{documentId}/summary`

## Ops & Audit
- `GET /api/v1/audit/logs`
- `GET /api/v1/health`
