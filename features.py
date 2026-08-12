
from datetime import timedelta

from feast import Entity, FeatureView, FileSource, Field
from feast.types import Float32


# ==========================================
# STUDENT ENTITY
# ==========================================

student = Entity(
    name="student",
    join_keys=["student_id"],
    description="Unique identifier for each student"
)


# ==========================================
# OFFLINE DATA SOURCE
# ==========================================

student_source = FileSource(
    path="/content/student_skill_features.parquet",
    timestamp_field="event_timestamp"
)


# ==========================================
# FEATURE VIEW
# ==========================================

student_skill_features = FeatureView(
    name="student_skill_features",

    entities=[student],

    ttl=timedelta(days=3650),

    schema=[
        Field(name="technical_skill_avg", dtype=Float32),
        Field(name="academic_score", dtype=Float32),
        Field(name="experience_score", dtype=Float32),
        Field(name="career_readiness_score", dtype=Float32),

        Field(name="Coding_Score", dtype=Float32),
        Field(name="SQL_Score", dtype=Float32),
        Field(name="Web_Score", dtype=Float32),
        Field(name="DSA_Score", dtype=Float32),
        Field(name="Aptitude_Score", dtype=Float32),
        Field(name="Communication_Score", dtype=Float32),
        Field(name="Cloud_Score", dtype=Float32),
        Field(name="ML_Score", dtype=Float32),

        Field(name="Projects_Completed", dtype=Float32),
        Field(name="Certifications", dtype=Float32),
        Field(name="Internships", dtype=Float32),
        Field(name="Mock_Interviews", dtype=Float32),
    ],

    online=True,

    source=student_source,

    tags={
        "project": "student-skill-gap",
        "domain": "education"
    }
)
