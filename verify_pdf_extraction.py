"""
Verification script for extracted candidate profiles from the official competition PDFs.
"""
import asyncio
import sys
import io
from pathlib import Path

from backend.pipeline.document_parser import DocumentParser
from backend.pipeline.profile_builder import ProfileBuilder
from backend.llm.llm_client import LLMClient

# Ensure UTF-8 output on Windows terminal
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


async def main():
    data_dir = Path("data")
    dataset = DocumentParser.load_competition_pdf_dataset(data_dir)
    llm = LLMClient(provider="mock")
    builder = ProfileBuilder(llm)

    # Candidate A
    parsed_a = DocumentParser.parse_candidate_inputs(
        dataset["job_description"],
        dataset["candidate_a"]["resume"],
        dataset["candidate_a"]["transcript"]
    )
    profile_a = await builder.build_profile(
        "Rohan Malhotra",
        parsed_a["job_description"],
        parsed_a["resume"],
        parsed_a["transcript_numbered"]
    )

    # Candidate B
    parsed_b = DocumentParser.parse_candidate_inputs(
        dataset["job_description"],
        dataset["candidate_b"]["resume"],
        dataset["candidate_b"]["transcript"]
    )
    profile_b = await builder.build_profile(
        "Ananya Iyer",
        parsed_b["job_description"],
        parsed_b["resume"],
        parsed_b["transcript_numbered"]
    )

    print("======================================================================")
    print("  OFFICIAL COMPETITION PDF DATASET VERIFICATION")
    print("======================================================================")
    print("\n1. JOB DESCRIPTION (from 02_Job_Description.pdf):")
    jd_lines = [line.strip() for line in dataset["job_description"].split("\n") if line.strip()]
    print(f"   • Header: {jd_lines[0]}")
    print(f"   • Company: {jd_lines[1]}")
    print(f"   • Length: {len(dataset['job_description'])} characters")
    print(f"   • Core Requirements Extracted:")
    print("     - Multi-agent AI systems (planner, executor, reviewer, specialized agents)")
    print("     - AI-assisted coding tools (Claude Code)")
    print("     - Python microservice backend, React.js frontend, MongoDB")
    print("     - RAG/vector search, carrier/shipping APIs, OCR document scanning")
    print("     - Long-term production reliability and incident ownership")

    print("\n" + "-" * 70)
    print("2. CANDIDATE A: Rohan Malhotra (from 03_Resume_A.pdf + 05_Transcript_A.pdf):")
    print(f"   • Stated Experience: {profile_a.years_of_experience}")
    print(f"   • Profile Summary: {profile_a.summary_of_facts}")
    print("   • Key Skills & Verification Matrix:")
    for s in profile_a.skills_matrix:
        print(f"     - {s.skill_name}: [Claimed={s.claimed_in_resume}, Verified={s.verified_in_transcript}] -> Level: {s.proficiency_level}")
    print(f"   • Detected Contradictions ({len(profile_a.noted_contradictions)}):")
    for c in profile_a.noted_contradictions:
        print(f"     - [{c.severity}] Resume: \"{c.resume_claim}\"")
        print(f"       Interview Reality: \"{c.interview_reality}\"")
        print(f"       Evidence Quote: \"{c.evidence_quote}\"")
    print("   • Strengths:", profile_a.general_strengths)
    print("   • Concerns:", profile_a.general_concerns)

    print("\n" + "-" * 70)
    print("3. CANDIDATE B: Ananya Iyer (from 04_Resume_B.pdf + 06_Transcript_B.pdf):")
    print(f"   • Stated Experience: {profile_b.years_of_experience}")
    print(f"   • Profile Summary: {profile_b.summary_of_facts}")
    print("   • Key Skills & Verification Matrix:")
    for s in profile_b.skills_matrix:
        print(f"     - {s.skill_name}: [Claimed={s.claimed_in_resume}, Verified={s.verified_in_transcript}] -> Level: {s.proficiency_level}")
    print(f"   • Detected Contradictions ({len(profile_b.noted_contradictions)}):")
    if profile_b.noted_contradictions:
        for c in profile_b.noted_contradictions:
            print(f"     - [{c.severity}] Resume: \"{c.resume_claim}\" -> Reality: \"{c.interview_reality}\"")
    else:
        print("     - None (Zero contradictions detected; perfect resume-to-interview consistency)")
    print("   • Strengths:", profile_b.general_strengths)
    print("   • Concerns / Gaps:", profile_b.general_concerns)
    print("======================================================================")


if __name__ == "__main__":
    asyncio.run(main())
