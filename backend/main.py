from fastapi import FastAPI, UploadFile, Form, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from parser import parse_resume
from ai_engine import optimize_content
from ats_score import calculate_ats_score
from pdf_generator import generate_pdf

app = FastAPI()

# ✅ CORS (frontend support)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Serve generated PDFs
app.mount("/files", StaticFiles(directory="."), name="files")


@app.post("/process")
async def process_resume(
    file: UploadFile = File(...),
    jd: str = Form(...),
    mode: str = Form(...)
):

    print("\n🔵 REQUEST RECEIVED")
    print("📄 Filename:", file.filename)
    print("📌 Mode:", mode)

    # ❌ File validation
    if not file.filename or not file.filename.lower().endswith((".pdf", ".docx")):
        return {"success": False, "error": "Only PDF and DOCX allowed"}

    if mode not in ["resume", "cv"]:
        return {"success": False, "error": "Invalid mode (resume/cv only)"}

    try:
        # 📦 Read file
        content = await file.read()
        print("📦 File size:", len(content))

        # 🔍 STEP 1: PARSE RESUME
        parsed_data = parse_resume(content, file.filename)

        print("\n🟡 EXTRACTED RESUME TEXT (preview):")
        print(parsed_data[:1000])
        print("--------------------------------------------------")

        if not parsed_data:
            return {"success": False, "error": "Could not extract resume text"}

        # 🤖 STEP 2: AI PROCESSING
        print("\n🟠 CALLING AI ENGINE...")

        optimized = optimize_content(parsed_data, jd, mode)

        # ❌ AI failure handling
        if not optimized or optimized.startswith("ERROR"):
            print("❌ AI ENGINE FAILED")
            return {
                "success": False,
                "error": "AI engine failed (check Ollama or model)"
            }

        print("\n🟢 AI OUTPUT (preview):")
        print(optimized[:1000])
        print("--------------------------------------------------")

        # 📊 STEP 3: ATS SCORE
        score = calculate_ats_score(optimized, jd)
        print("🔵 ATS SCORE:", score)

        # 📄 STEP 4: PDF GENERATION
        pdf_filename = generate_pdf(optimized)
        pdf_url = f"http://127.0.0.1:8000/files/{pdf_filename}"

        print("📥 PDF GENERATED:", pdf_url)

        # ✅ RESPONSE
        return {
            "success": True,
            "data": {
                "optimized_resume": optimized,
                "ats_score": score,
                "download_url": pdf_url
            }
        }

    except Exception as e:
        print("❌ SERVER ERROR:", str(e))
        return {
            "success": False,
            "error": str(e)
        }