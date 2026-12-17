# lets build a resume parser abd resume grading mini project

import os
from pathlib import Path
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from groq import Groq, BadRequestError
import json
from pypdf import PdfReader
from docx import Document


PROJECT_ROOT=Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

llm=Groq(api_key=os.getenv("GROQ_API_KEY"))
model="openai/gpt-oss-120b"

job_description="""    
Software Development Engineer - 2027
Bristol, BST, GBR
•
Edinburgh, MLN, GBR
•
London, GBR
•
Cambridge, GBR
•
Swansea, GBR
Full time
Posted Oct 27, 2026
ID: 10590147
Description
Do you want to solve real customer problems through innovative technology? Do you enjoy working on scalable services in a collaborative team environment? Do you want to see your code directly impact millions of customers worldwide?

At Amazon, we hire the best minds in technology to innovate and build on behalf of our customers. Customer obsession is part of our company DNA, which has made us one of the world's most beloved brands.

Our Software Development Engineers (SDEs) use modern technology to solve complex problems while seeing their work's impact first-hand. The challenges SDEs solve at Amazon are meaningful and influence millions of customers, sellers, and products globally. We seek individuals passionate about creating new products, features, and services while managing ambiguity in an environment where development cycles are measured in weeks, not years.

At Amazon, we believe in ownership at every level. As an SDE-I, you'll own the entire lifecycle of your code - from design through deployment and ongoing operations. This ownership mindset, combined with our commitment to operational excellence, ensures we deliver the highest quality solutions for our customers.

We're looking for curious minds who think big and want to define tomorrow's technology. At Amazon, you'll grow into the high-impact engineer you know you can be, supported by a culture of learning and mentorship. Every day brings exciting new challenges and opportunities for personal growth.

Key job responsibilities
- Collaborate and communicate effectively with experienced cross-disciplinary Amazonians to design, build, and operate innovative products and services that delight our customers, while participating in technical discussions to drive solutions forward.

- Break down complex, ambiguous problems into well-defined, solvable components before implementation.

- Contribute to the design and development of scalable, reliable services, with distributed-systems scope varying by team.

- Conduct code reviews as a core engineering practice, providing constructive feedback and validating correctness.

- Contribute to clear and accurate technical documentation.

- Use GenAI and AI-powered tools to enhance development productivity, and critically validate, verify, and integrate AI-generated code, exercising sound judgement about when to trust AI output.

- Write clean, maintainable code following best practices and design patterns.

- Work in an agile environment practicing CI/CD principles while participating in operational responsibilities including on-call duties.

- Demonstrate operational excellence through monitoring, troubleshooting, and resolving production issues.
Basic qualifications
Experience using AI-assisted development tools in academic or professional settings
Experience with at least one general-purpose programming language such as Java, Python, C++, C#, Go, Rust, or TypeScript
Experience with data structure implementation, basic algorithm development, and/or object-oriented design principles
Currently has, or is in the process of obtaining, a Bachelor's degree or above in Computer Science, Computer Engineering, Data Science, Information Systems, or related STEM fields
Preferred qualifications
Experience with one or more of the following: Cloud platforms (preferably AWS), Database systems (SQL and NoSQL), Contributing to open-source projects, Version control systems, Debugging and troubleshooting complex systems
Demonstrated ability to learn and adapt to new technologies quickly
Demonstrated ownership and initiative in seeing work through from design to operation
Basic understanding of software development lifecycle (SDLC)
Strong problem decomposition, problem-solving, and analytical skills
Excellent written and verbal communication skills
Amazon is an equal opportunities employer. We believe passionately that employing a diverse workforce is central to our success. We make recruiting decisions based on your experience and skills. We value your passion to discover, invent, simplify and build. Protecting your privacy and the security of your data is a longstanding top priority for Amazon. Please consult our Privacy Notice (https://www.amazon.jobs/en/privacy_page(opens in a new tab)) to know more about how we collect, use and transfer the personal data of our candidates.

Amazon is an equal opportunity employer and does not discriminate on the basis of protected veteran status, disability, or other legally protected status.

Our inclusive culture empowers Amazonians to deliver the best results for our customers. If you have a disability and need a workplace accommodation or adjustment during the application and hiring process, including support for the interview or onboarding process, please visit https://amazon.jobs/content/en/how-we-hire/accommodations(opens in a new tab) for more information. If the country/region you’re applying in isn’t listed, please contact your Recruiting Partner.



"""


class Job_Details(BaseModel):
    job_title:str
    location:list[str]
    employment_type:str
    description:str
    preferred_skills:list[str]
    required_skills:list[str]
    key_responsibilities:list[str]
    education_requirements:list[str]
    minimum_experience:float | None = None

jd_schema=Job_Details.model_json_schema()

messages=[
    {
        "role":"system",
        "content": (
        "You are a job description extraction assistant.\n"
        "Analyze the job description and extract the following information:\n"
        "Return all extracted information in json format matching the following schema:\n"
        f"{json.dumps(jd_schema, indent=4)}\n\n"
        "Do not return the schema itself.\n"
        "If minimum experience is not mentioned in the job description, "
        "return null for that field.\n"
        "Fill the schema with actual information extracted from the job description.\n"
        "Do not invent or assume information."
        "Extraction rules:\n"
        "1. Extract mandatory qualifications only into required_skills.\n"
        "2. Extract desirable qualifications into preferred_skills.\n"
        "3. Do not move preferred qualifications into required_skills.\n"
        "4. Extract technical skills separately from general responsibilities.\n"
        "5. Do not interpret job level or graduation year as minimum work experience.\n"
        "6. If minimum experience is not explicitly mentioned, return null.\n"
)
    },
    {
        "role":"user",
        "content":f"Analyze the following job description {job_description}"
    }
]

raw_response=llm.chat.completions.create(messages=messages, model=model, temperature=0.5, max_tokens=1500, response_format={"type":"json_object"})
raw_json=raw_response.choices[0].message.content

# convert response into json format 
job=json.loads(raw_json)

job_data=Job_Details(**job)

# print("\n" + "=" * 65)
# print("                 EXTRACTED JOB DETAILS")
# print("=" * 65)

# print(f"\nJob Title              : {job_data.job_title}")
# print(f"Location               : {job_data.location}")
# print(f"Employment Type        : {job_data.employment_type}")
# print(f"Minimum Experience     : {job_data.minimum_experience}")

# print("\n" + "-" * 65)
# print("SKILLS")
# print("-" * 65)

# print(f"\nRequired Skills        : {job_data.required_skills}")
# print(f"\nPreferred Skills       : {job_data.preferred_skills}")

# print("\n" + "-" * 65)
# print("JOB DESCRIPTION")
# print("-" * 65)

# print(f"\nKey Responsibilities:\n{job_data.key_responsibilities}")
# print(f"\nEducation Requirements:\n{job_data.education_requirements}")
# print(f"\nDescription:\n{job_data.description}")

# print("\n" + "=" * 65)
# print("                  END OF JOB DETAILS")
# print("=" * 65 + "\n")


def extract_docx_text(doc_path):
    doc = Document(doc_path)
    parts = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    
    # Resumes frequently store details inside layout tables
    for table in doc.tables:
        for row in table.rows:
            row_text = [cell.text.strip() for cell in row.cells if cell.text.strip()]
            if row_text:
                parts.append(" | ".join(row_text))
                
    text= "\n".join(parts)
    if not text.strip():
        print("No text extracted from file skipping this document...")
        return None
    return text


def resume_uploader(resumepath):
    extracted_resumes = {}

    if not os.path.isdir(resumepath):
        raise FileNotFoundError(
            f"Folder of resume does not exist: {resumepath}"
        )

    for file in os.listdir(resumepath):
        file_path = os.path.join(resumepath, file)
        lower_file = file.lower()

        if lower_file.endswith(".pdf"):
            try:
                pdf_reader = PdfReader(file_path)
                text = ""

                for page in pdf_reader.pages:
                    text += page.extract_text() or ""

                if not text.strip():
                    print(f"Warning: No text extracted from {file}. Skipping...")
                    continue

                extracted_resumes[file] = text

            except Exception as e:
                print(f"Error reading file {file}: {e}")

        elif lower_file.endswith(".docx"):
            try:
                text = extract_docx_text(file_path)

                if text is not None:
                    extracted_resumes[file] = text

            except Exception as e:
                print(f"Error reading {file}: {e}")

    return extracted_resumes


class Experience(BaseModel):
    company_name:str | None=None
    role:str | None=None
    work_duration:str | None=None
    description:str | None=None
    skills_used:list[str] | None=None
class Education(BaseModel):
    degree: str | None = None
    institution: str | None = None
    graduation_year: str | None = None


class Project(BaseModel):
    project_name: str | None = None
    description: str | None = None
    technologies: list[str] = Field(default_factory=list)
    achievements: list[str] = Field(default_factory=list)

class Resume_Details(BaseModel):
    name:str | None=None
    email:str | None=None
    phone_number:str | None=None

    total_experience_years:float | None=None
    technical_skills:list[str] 
    experiences:list[Experience] = Field(default_factory=list)
    education:list[Education]  = Field(default_factory=list)
    projects:list[Project] = Field(default_factory=list)
    certifications: list[str] = Field(default_factory=list)

resume_schema=Resume_Details.model_json_schema()


resume_message = [
    {
        "role": "system",
        "content": (
            "You are an expert resume parsing assistant.\n"
            "Analyze the provided resume and extract the candidate's information.\n"
            "Extract the following information according to the given JSON schema:\n"
            f"{json.dumps(resume_schema, indent=4)}\n\n"

            "Instructions:\n"
            "1. Extract only information explicitly mentioned in the resume.\n"
            "2. Do not invent, assume, or fabricate information.\n"
            "3. If a string or numeric field is missing, return null.\n"
            "4. If a list field has no information, return an empty list [].\n"
            "5. Extract all relevant technical and non-technical skills.\n"
            "6. Extract work experience, including company names, job titles, "
            "responsibilities, and employment dates.\n"
            "7. Extract educational qualifications, institutions, and graduation years.\n"
            "8. Extract projects, including descriptions, technologies, and achievements.\n"
            "9. Preserve the original meaning of the candidate's experience and achievements.\n"
            "10. Do not confuse projects with professional work experience.\n"
            "11. Return valid JSON matching the provided schema.\n"
            "12. Do not return explanations, comments, or the schema itself.\n"
        )
    }
]

def extract_candidate_details(resumepath):
    resumes=resume_uploader(resumepath)
    candidate_data={}
    for resume, resume_text in resumes.items():
        messages = [
            resume_message[0],
            {
                "role": "user",
                "content": (
                    "Parse the following resume and extract the candidate's details:\n\n"
                    f"{resume_text}"
                )
            }
        ]
        response=llm.chat.completions.create(messages=messages, model=model, temperature=0, max_tokens=3500, response_format={"type":"json_object"})
        response_json=response.choices[0].message.content
        parsed_candidate=json.loads(response_json)
        candidate=Resume_Details(**parsed_candidate)
        candidate_data[resume]=candidate.model_dump()
    return candidate_data

comparison_message = [
    {
        "role": "system",
        "content": (
            "You are an expert resume evaluation and job matching assistant.\n"
            "Your task is to compare a candidate's extracted resume information "
            "against the extracted job description.\n\n"

            "Evaluate the following areas:\n"
            "1. Required skills matching.\n"
            "2. Preferred skills matching.\n"
            "3. Relevant professional work experience.\n"
            "4. Project relevance and practical skills demonstrated.\n"
            "5. Educational qualification matching.\n"
            "6. Certifications relevant to the job.\n"
            "7. Candidate strengths and skill gaps.\n\n"

            "Comparison instructions:\n"
            "- Perform semantic skill matching, not just exact keyword matching.\n"
            "- Consider skills demonstrated through projects and work experience.\n"
            "- Distinguish professional experience from project experience.\n"
            "- Identify exact, partial, and missing skill matches.\n"
            "- Compare experience against the job's minimum experience requirement.\n"
            "- Evaluate education against the stated job requirements.\n"
            "- Support your evaluation with evidence from the resume.\n"
            "- Do not invent, assume, or fabricate candidate qualifications.\n"
            "- If information is unavailable, mark it as unknown.\n"
            "- Do not penalize candidates for information that cannot be verified.\n\n"

            "Return a detailed and structured JSON response containing:\n"
            "- matched_required_skills\n"
            "- partially_matched_required_skills\n"
            "- missing_required_skills\n"
            "- matched_preferred_skills\n"
            "- partially_matched_preferred_skills\n"
            "- missing_preferred_skills\n"
            "- experience_evaluation\n"
            "- project_evaluation\n"
            "- education_evaluation\n"
            "- certification_evaluation\n"
            "- candidate_strengths\n"
            "- skill_gaps\n"
            "- supporting_evidence\n"
            "- overall_assessment\n\n"

            "Return valid JSON only. Do not include Markdown, explanations "
            "outside the JSON object, or fabricated information."
        )
    }
]

class Evaluation(BaseModel):
    score: float | None = Field(default=None, ge=0, le=100)
    explanation: str


class Comparison_Result(BaseModel):
    matched_required_skills: list[str] = Field(default_factory=list)
    partially_matched_required_skills: list[str] = Field(default_factory=list)
    missing_required_skills: list[str] = Field(default_factory=list)

    matched_preferred_skills: list[str] = Field(default_factory=list)
    partially_matched_preferred_skills: list[str] = Field(default_factory=list)
    missing_preferred_skills: list[str] = Field(default_factory=list)

    experience_evaluation: Evaluation
    project_evaluation: Evaluation
    education_evaluation: Evaluation
    certification_evaluation: Evaluation

    candidate_strengths: list[str] = Field(default_factory=list)
    skill_gaps: list[str] = Field(default_factory=list)
    supporting_evidence: list[str] = Field(default_factory=list)
    overall_assessment: str



def comparison_logic(job_data, resume_data):
    comparison_results = {}

    for filename, candidate in resume_data.items():
        messages = [
            {
                "role": "system",
                "content": (
                    comparison_message[0]["content"]
                    + "\n\nReturn JSON matching this schema:\n"
                    + json.dumps(
                        Comparison_Result.model_json_schema(),
                        indent=4
                    )
                    + "\n\nIMPORTANT SKILL CLASSIFICATION RULES:\n"
                    + "1. Classify every job skill exactly once.\n"
                    + "2. Use exact original skill names from the job description.\n"
                    + "3. Never omit, duplicate, or invent a skill.\n"
                    + "4. Classify skills as matched, partially matched, or missing.\n"
                    + "5. Project evidence can demonstrate a skill match.\n"
                    + "6. Do not count project experience as professional experience.\n"
                    + "7. Return null for evaluation scores when evidence is insufficient.\n"
                    + "8. Every evaluation must contain score and explanation.\n"
                    + "9. Return one valid JSON object only.\n"
                    + "10. Do not add extra braces, Markdown, or text outside JSON.\n"
                )
            },
            {
                "role": "user",
                "content": (
                    "Compare the following job requirements with the candidate's resume.\n\n"
                    f"JOB DETAILS:\n{json.dumps(job_data.model_dump(), indent=4)}\n\n"
                    f"CANDIDATE DETAILS:\n{json.dumps(candidate, indent=4)}"
                )
            }
        ]

        comparison_json = None

        for attempt in range(2):
            try:
                response = llm.chat.completions.create(
                    messages=messages,
                    model=model,
                    temperature=0,
                    max_tokens=4000,
                    response_format={"type": "json_object"}
                )

                comparison_json = response.choices[0].message.content

                if not comparison_json:
                    raise ValueError(
                        f"Empty comparison response for {filename}"
                    )

                break

            except BadRequestError as e:
                if attempt == 0:
                    print(f"Invalid JSON for {filename}. Retrying...")
                    messages.append({
                        "role": "user",
                        "content": (
                            "Your previous response was invalid JSON. "
                            "Generate the complete response again. "
                            "Return exactly one valid JSON object matching "
                            "the supplied schema. Check all braces and commas."
                        )
                    })
                else:
                    raise RuntimeError(
                        f"Comparison failed for {filename} after retry: {e}"
                    ) from e

        try:
            comparison_result = Comparison_Result.model_validate_json(
                comparison_json
            )
            comparison_results[filename] = comparison_result.model_dump()

        except Exception as e:
            raise ValueError(
                f"JSON or schema validation failed for {filename}: {e}"
            ) from e

    return comparison_results


def calculate_skill_score(job_skills, matched, partial, missing):

    def normalize(skills):
        return [skill.strip().casefold() for skill in skills]

    expected = normalize(job_skills)
    matched = normalize(matched)
    partial = normalize(partial)
    missing = normalize(missing)

    classified = matched + partial + missing

    # Check for duplicate classifications
    if len(classified) != len(set(classified)):
        raise ValueError("Duplicate skill classifications detected.")

    # Check for missing or invented skills
    if set(classified) != set(expected):
        raise ValueError(
            "Skill classifications do not match job requirements."
        )

    total_skills = len(expected)

    if total_skills == 0:
        return None

    score = (
        len(matched) + (0.5 * len(partial))
    ) / total_skills * 100

    return round(score, 2)
def candidate_score(comparison_result, job_data):

    # 1. Calculate required skills score
    required_score = calculate_skill_score(
        job_data.required_skills,
        comparison_result.get("matched_required_skills", []),
        comparison_result.get("partially_matched_required_skills", []),
        comparison_result.get("missing_required_skills", [])
    )

    # 2. Calculate preferred skills score
    preferred_score = calculate_skill_score(
        job_data.preferred_skills,
        comparison_result.get("matched_preferred_skills", []),
        comparison_result.get("partially_matched_preferred_skills", []),
        comparison_result.get("missing_preferred_skills", [])
    )

    # 3. Extract evaluation scores
    def get_score(field):

        evaluation = comparison_result.get(field)

        if not isinstance(evaluation, dict):
            return None

        score = evaluation.get("score")

        if score is None:
            return None

        score = float(score)

        if not 0 <= score <= 100:
            raise ValueError(
                f"Invalid score in {field}: {score}"
            )

        return score

    experience_score = get_score("experience_evaluation")
    project_score = get_score("project_evaluation")
    education_score = get_score("education_evaluation")
    certification_score = get_score("certification_evaluation")

    # 4. Define category weights
    category_weights = {
        "required_skills": (required_score, 0.35),
        "experience": (experience_score, 0.25),
        "projects": (project_score, 0.15),
        "education": (education_score, 0.10),
        "preferred_skills": (preferred_score, 0.10),
        "certifications": (certification_score, 0.05)
    }

    # 5. Calculate weighted scores
    weighted_scores = {
        category: score * weight
        for category, (score, weight) in category_weights.items()
        if score is not None
    }

    # 6. Calculate available weight
    available_weight = sum(
        weight
        for score, weight in category_weights.values()
        if score is not None
    )

    # 7. Calculate overall score
    overall_score = (
        sum(weighted_scores.values()) / available_weight
        if available_weight > 0
        else None
    )

    # 8. Calculate scoring coverage
    coverage_percentage = available_weight * 100

    # 9. Return scoring report
    return {
        "category_scores": {
            category: round(score, 2) if score is not None else None
            for category, (score, weight) in category_weights.items()
        },

        "weighted_scores": {
            category: round(score, 2)
            for category, score in weighted_scores.items()
        },

        "overall_score": (
            round(overall_score, 2)
            if overall_score is not None
            else None
        ),

        "coverage_percentage": round(coverage_percentage, 2)
    }



def main():

    resume_path = (
        "/Users/abhishek/Desktop/The_Execution/"
        "code-sessions/src/code_sessions/resume"
    )

    print("\n" + "=" * 75)
    print("                 RESUME SCREENING AND GRADING")
    print("=" * 75)

    # Step 1: Extract resumes
    print("\n[1/3] Extracting candidate resumes...")

    resume_data = extract_candidate_details(resume_path)

    if not resume_data:
        print("No valid resumes found. Please check your resume folder.")
        return

    print(f"Successfully extracted {len(resume_data)} candidate(s).")

    # Step 2: Compare candidates
    print("\n[2/3] Comparing candidates against job requirements...")

    comparison_results = comparison_logic(job_data, resume_data)

    # Step 3: Score and display results
    print("\n[3/3] Generating candidate scoring reports...")

    all_scores = []

    for filename, result in comparison_results.items():

        score_report = candidate_score(result, job_data)

        overall_score = score_report["overall_score"]

        all_scores.append({
            "filename": filename,
            "score": overall_score,
            "coverage": score_report["coverage_percentage"]
        })

        print("\n" + "=" * 75)
        print(f"CANDIDATE: {filename}")
        print("=" * 75)

        print("\n--- OVERALL SCORE ---")
        print(
            f"Overall Score: "
            f"{overall_score if overall_score is not None else 'N/A'} / 100"
        )
        print(
            f"Scoring Coverage: "
            f"{score_report['coverage_percentage']}%"
        )

        print("\n--- CATEGORY SCORES ---")

        for category, score in score_report["category_scores"].items():
            print(f"{category.replace('_', ' ').title():25}: "
                  f"{score if score is not None else 'N/A'}")

        print("\n--- WEIGHTED CONTRIBUTIONS ---")

        for category, score in score_report["weighted_scores"].items():
            print(f"{category.replace('_', ' ').title():25}: {score}")

        print("\n--- REQUIRED SKILLS ---")

        for category in [
            "matched_required_skills",
            "partially_matched_required_skills",
            "missing_required_skills"
        ]:
            print(f"\n{category.replace('_', ' ').title()}:")
            skills = result.get(category, [])
            print("\n".join(f"  - {skill}" for skill in skills) or "  None")

        print("\n--- PREFERRED SKILLS ---")

        for category in [
            "matched_preferred_skills",
            "partially_matched_preferred_skills",
            "missing_preferred_skills"
        ]:
            print(f"\n{category.replace('_', ' ').title()}:")
            skills = result.get(category, [])
            print("\n".join(f"  - {skill}" for skill in skills) or "  None")

        print("\n--- EVALUATION EXPLANATIONS ---")

        for category in [
            "experience_evaluation",
            "project_evaluation",
            "education_evaluation",
            "certification_evaluation"
        ]:
            evaluation = result.get(category, {})
            print(f"\n{category.replace('_', ' ').title()}")

            print(f"Score: {evaluation.get('score', 'N/A')}")
            print(f"Explanation: {evaluation.get('explanation', 'N/A')}")

        print("\n--- CANDIDATE STRENGTHS ---")
        for item in result.get("candidate_strengths", []):
            print(f"- {item}")

        print("\n--- SKILL GAPS ---")
        for item in result.get("skill_gaps", []):
            print(f"- {item}")

        print("\n--- SUPPORTING EVIDENCE ---")
        for item in result.get("supporting_evidence", []):
            print(f"- {item}")

        print("\n--- OVERALL ASSESSMENT ---")
        print(result.get("overall_assessment", "N/A"))

    # Final ranking
    print("\n" + "=" * 75)
    print("                    FINAL CANDIDATE RANKING")
    print("=" * 75)

    ranked_candidates = sorted(
        all_scores,
        key=lambda x: (
            x["score"] is not None,
            x["score"] if x["score"] is not None else -1
        ),
        reverse=True
    )

    for rank, candidate in enumerate(ranked_candidates, start=1):
        score = (
            f"{candidate['score']}/100"
            if candidate["score"] is not None
            else "N/A"
        )

        print(
            f"{rank}. {candidate['filename']} | "
            f"Score: {score} | "
            f"Coverage: {candidate['coverage']}%"
        )

    print("\n" + "=" * 75)
    print("                  SCREENING COMPLETED")
    print("=" * 75)


if __name__ == "__main__":
    main()






