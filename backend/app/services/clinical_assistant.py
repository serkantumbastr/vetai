from app.schemas.clinical import ClinicalAssistantRequest, ClinicalAssistantResponse, DifferentialDiagnosis, UrgencyLevel


class ClinicalAssistantService:
    """Prompt-engineering + orchestration katmanı için başlangıç servis sınıfı."""

    async def analyze(self, payload: ClinicalAssistantRequest) -> ClinicalAssistantResponse:
        # NOTE: Üretimde burada RAG, OpenAI istemcisi, güvenlik filtreleri ve audit log tetiklenmelidir.
        red_flags = []
        if any("şok" in s.lower() or "collapse" in s.lower() for s in payload.symptoms):
            red_flags.append("Septisemi veya dolaşım kolapsı şüphesi")

        return ClinicalAssistantResponse(
            differentials=[
                DifferentialDiagnosis(
                    diagnosis="Akut gastroenteritis",
                    probability=0.42,
                    rationale="Kusma + ishal + abdominal hassasiyet kombine bulgusu",
                ),
                DifferentialDiagnosis(
                    diagnosis="Pankreatit",
                    probability=0.28,
                    rationale="İştahsızlık ve kraniyal abdominal ağrı ile uyumlu",
                ),
            ],
            recommended_tests=["CBC", "Biyokimya paneli", "Abdominal USG", "cPL/fPL"],
            urgency=UrgencyLevel.high if red_flags else UrgencyLevel.medium,
            treatment_approaches=[
                "IV sıvı tedavisi",
                "Antiemetik protokol",
                "Mide koruyucu",
            ],
            literature_summary="Son 5 yıllık küçük hayvan çalışmalarında erken sıvı resüsitasyonu prognozu iyileştirir.",
            red_flags=red_flags,
        )
