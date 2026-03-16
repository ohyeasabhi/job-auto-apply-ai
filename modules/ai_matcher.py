from sentence_transformers import SentenceTransformer, util

# load local embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def load_resume():
    with open("resume.txt", "r", encoding="utf-8") as f:
        return f.read()

resume_text = load_resume()

# create resume embedding once
resume_embedding = model.encode(
    resume_text,
    normalize_embeddings=True
)

def match_job(job_description):

    if not job_description:
        return 0.0

    job_embedding = model.encode(
        job_description,
        normalize_embeddings=True
    )

    score = util.cos_sim(resume_embedding, job_embedding)

    return float(score)