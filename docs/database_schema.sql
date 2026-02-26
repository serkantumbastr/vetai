CREATE EXTENSION IF NOT EXISTS citext;

CREATE SCHEMA IF NOT EXISTS core;
CREATE SCHEMA IF NOT EXISTS clinical;
CREATE SCHEMA IF NOT EXISTS audit;

CREATE TABLE core.clinics (
  id UUID PRIMARY KEY,
  name TEXT NOT NULL,
  plan TEXT NOT NULL CHECK (plan IN ('basic', 'pro', 'enterprise')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE core.users (
  id UUID PRIMARY KEY,
  clinic_id UUID NOT NULL REFERENCES core.clinics(id),
  role TEXT NOT NULL CHECK (role IN ('admin', 'veterinarian', 'technician', 'manager')),
  email CITEXT UNIQUE NOT NULL,
  full_name TEXT NOT NULL,
  password_hash TEXT NOT NULL,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE clinical.patients (
  id UUID PRIMARY KEY,
  clinic_id UUID NOT NULL REFERENCES core.clinics(id),
  encrypted_owner_name BYTEA NOT NULL,
  owner_phone TEXT,
  pet_name TEXT NOT NULL,
  species TEXT NOT NULL CHECK (species IN ('cat', 'dog')),
  breed TEXT,
  birth_date DATE,
  sex TEXT,
  neutered BOOLEAN,
  weight_kg NUMERIC(5,2),
  bcs_score NUMERIC(3,1),
  obesity_risk_score NUMERIC(5,2) DEFAULT 0,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE clinical.visits (
  id UUID PRIMARY KEY,
  patient_id UUID NOT NULL REFERENCES clinical.patients(id),
  vet_user_id UUID NOT NULL REFERENCES core.users(id),
  complaint TEXT NOT NULL,
  findings JSONB NOT NULL,
  diagnosis TEXT,
  treatment_plan TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE clinical.lab_results (
  id UUID PRIMARY KEY,
  visit_id UUID NOT NULL REFERENCES clinical.visits(id),
  panel_name TEXT NOT NULL,
  values JSONB NOT NULL,
  flagged_values JSONB NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE clinical.vaccinations (
  id UUID PRIMARY KEY,
  patient_id UUID NOT NULL REFERENCES clinical.patients(id),
  vaccine_name TEXT NOT NULL,
  applied_at DATE NOT NULL,
  next_due_date DATE,
  status TEXT NOT NULL CHECK (status IN ('completed', 'due', 'overdue'))
);

CREATE TABLE audit.event_logs (
  id BIGSERIAL PRIMARY KEY,
  clinic_id UUID,
  user_id UUID,
  action TEXT NOT NULL,
  entity_type TEXT,
  entity_id TEXT,
  metadata JSONB,
  ip_address INET,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
