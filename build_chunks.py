from utilities.parse_policies import extract_chunks_from_pdf
from utilities.embed_store import build_vector_db

# Load and chunk policies
leave_chunks = extract_chunks_from_pdf("data/HR Leave Policy.pdf")
travel_chunks = extract_chunks_from_pdf("data/HR Travel Policy.pdf")

# Build vector DBs (automatically persists)
build_vector_db("leave", leave_chunks)
build_vector_db("travel", travel_chunks)

print("✅ Vector DBs built successfully!")
