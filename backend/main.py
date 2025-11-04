"""
Talaba-AI Backend API
Modern Python 3.13+ application with FastAPI
"""

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import asyncio
import logging
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta
import json
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Talaba-AI API",
    description="AI-powered education platform API",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer(auto_error=False)

# In-memory storage (in production, use proper database)
user_profiles: Dict[str, Dict[str, Any]] = {}
study_materials: Dict[str, Dict[str, Any]] = {}
test_results: Dict[str, List[Dict[str, Any]]] = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan management"""
    # Startup
    logger.info("🚀 Talaba-AI Backend starting...")
    yield
    # Shutdown
    logger.info("🛑 Talaba-AI Backend shutting down...")

# Apply lifespan
app.router.add_event_handler("startup", lambda: logger.info("API ready!"))

# Models
from pydantic import BaseModel, EmailStr, Field
from enum import Enum

class UserRole(str, Enum):
    STUDENT = "student"
    TEACHER = "teacher"
    APPLICANT = "applicant"

class Language(str, Enum):
    UZBEK = "uzbek"
    RUSSIAN = "russian"
    ENGLISH = "english"

class ThemeMode(str, Enum):
    DAY = "day"
    NIGHT = "night"

class UserProfile(BaseModel):
    id: str
    email: EmailStr
    full_name: str
    role: UserRole
    language: Language = Language.UZBEK
    country: str = "Uzbekistan"
    theme: ThemeMode = ThemeMode.DAY
    interests: List[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class StudyMaterial(BaseModel):
    id: str
    title: str
    content: str
    type: str  # "pdf", "video", "audio", "document"
    subject: str
    difficulty_level: int = Field(ge=1, le=10)
    created_by: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class TestQuestion(BaseModel):
    id: str
    question: str
    options: List[str]
    correct_answer: int
    subject: str
    difficulty: int = Field(ge=1, le=10)
    explanation: Optional[str] = None

class TestResult(BaseModel):
    id: str
    user_id: str
    test_id: str
    score: int
    total_questions: int
    completed_at: datetime = Field(default_factory=datetime.utcnow)
    answers: List[int]

# AI Service (Mock implementation)
class AIService:
    """AI service for generating study materials and answering questions"""
    
    @staticmethod
    async def generate_study_material(topic: str, subject: str, difficulty: int) -> Dict[str, Any]:
        """Generate study material using AI"""
        await asyncio.sleep(0.1)  # Simulate AI processing
        
        materials = {
            "matematika": {
                "title": f"{topic} - Matematika",
                "content": f"{topic} mavzusi bo'yicha batafsil tushuntirish:\n\n"
                          f"1. Asosiy tushunchalar\n2. Masalalar yechish usullari\n"
                          f"3. Amaliy mashq qilish\n\n"
                          f"Murakkablik darajasi: {difficulty}/10",
                "type": "text",
                "difficulty": difficulty
            },
            "fizika": {
                "title": f"{topic} - Fizika",
                "content": f"{topic} bo'yicha fizik qonunlar va formulalar:\n\n"
                          f"• Asosiy qonunlar\n• Hisoblash formulalari\n"
                          f"• Amaliy qo'llash\n\n"
                          f"Murakkablik darajasi: {difficulty}/10",
                "type": "text", 
                "difficulty": difficulty
            },
            "kimyo": {
                "title": f"{topic} - Kimyo",
                "content": f"{topic} bo'yicha kimyoviy jarayonlar:\n\n"
                          f"• Kimyoviy reaktsiyalar\n• Molekular tuzilishi\n"
                          f"• Eksperimental ma'lumotlar\n\n"
                          f"Murakkablik darajasi: {difficulty}/10",
                "type": "text",
                "difficulty": difficulty
            }
        }
        
        return materials.get(subject.lower(), {
            "title": f"{topic} - {subject.title()}",
            "content": f"{topic} mavzusi bo'yicha ma'lumotlar:\n\n"
                      f"Asosiy tushunchalar va amaliy masalalar.\n"
                      f"Murakkablik darajasi: {difficulty}/10",
            "type": "text",
            "difficulty": difficulty
        })

    @staticmethod
    async def answer_question(question: str, context: str = "") -> Dict[str, Any]:
        """Answer question using AI"""
        await asyncio.sleep(0.2)  # Simulate AI processing
        
        # Simple mock responses based on keywords
        question_lower = question.lower()
        
        if "matematika" in question_lower or "math" in question_lower:
            return {
                "answer": "Bu matematik masala bo'yicha bosqichma-bosqich yechim:",
                "steps": [
                    "1. Masalani diqqat bilan o'qib chiqing",
                    "2. Berilgan ma'lumotlarni ajrating", 
                    "3. Kerakli formulani tanlang",
                    "4. Hisoblang va javobni tekshiring"
                ],
                "confidence": 0.85
            }
        elif "fizika" in question_lower:
            return {
                "answer": "Fizik masala yechish usullari:",
                "steps": [
                    "1. Berilgan kattaliklarni yozing",
                    "2. Mos qonunni toping",
                    "3. Formula tuzing",
                    "4. Hisoblang"
                ],
                "confidence": 0.82
            }
        else:
            return {
                "answer": f"'{question}' savolingiz bo'yicha:",
                "steps": [
                    "1. Savolning mazmunini tahlil qiling",
                    "2. Tegishli manbalardan foydalaning",
                    "3. Tushuntirishni ko'ring",
                    "4. Misollar bilan mustahkamlang"
                ],
                "confidence": 0.75
            }

    @staticmethod
    async def generate_test(subject: str, difficulty: int, count: int = 5) -> List[TestQuestion]:
        """Generate test questions using AI"""
        await asyncio.sleep(0.3)  # Simulate AI processing
        
        questions_db = {
            "matematika": [
                {
                    "question": "2x + 5 = 13 tenglamaning yechimi nima?",
                    "options": ["x = 3", "x = 4", "x = 5", "x = 6"],
                    "correct": 1,
                    "explanation": "2x = 13 - 5 = 8, x = 4"
                },
                {
                    "question": "25 sonining ildizi qanchaga teng?",
                    "options": ["3", "4", "5", "6"],
                    "correct": 2,
                    "explanation": "√25 = 5"
                },
                {
                    "question": "3a²b ifodaning darajasi qanchaga teng?",
                    "options": ["2", "3", "4", "5"],
                    "correct": 1,
                    "explanation": "Daraja: a² va b¹, jami 3"
                }
            ],
            "fizika": [
                {
                    "question": "O'quvchining tezligi 36 km/soat. Bu necha m/s ga teng?",
                    "options": ["5", "8", "10", "12"],
                    "correct": 2,
                    "explanation": "36 km/soat = 36 ÷ 3.6 = 10 m/s"
                },
                {
                    "question": "Qaysi kuch Nyutonning 2-qonuniga mos keladi?",
                    "options": ["F = ma", "F = mg", "F = kx", "F = ρVg"],
                    "correct": 0,
                    "explanation": "F = ma - Nyutonning 2-qonuni"
                }
            ],
            "kimyo": [
                {
                    "question": "H₂O molekulasida vodorod atomlari soni qanchaga teng?",
                    "options": ["1", "2", "3", "4"],
                    "correct": 1,
                    "explanation": "H₂O - 2 ta vodorod atomi"
                },
                {
                    "question": "Qaysi elementning kimyoviy belgisi Fe?",
                    "options": ["Temir", "Ftor", "Fransiy", "Qaloy"],
                    "correct": 0,
                    "explanation": "Fe - Temir elementining kimyoviy belgisi"
                }
            ]
        }
        
        subject_questions = questions_db.get(subject.lower(), [])
        selected = subject_questions[:count] if len(subject_questions) >= count else subject_questions
        
        return [
            TestQuestion(
                id=f"q_{i+1}",
                question=q["question"],
                options=q["options"],
                correct_answer=q["correct"],
                subject=subject,
                difficulty=difficulty,
                explanation=q["explanation"]
            )
            for i, q in enumerate(selected)
        ]

# Dependencies
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Optional[UserProfile]:
    """Get current user from JWT token (mock implementation)"""
    if not credentials:
        return None
    
    # Mock user lookup - in real app, decode JWT
    user_id = "user_123"  # Mock user ID
    return user_profiles.get(user_id)

# API Routes

@app.get("/")
async def root() -> Dict[str, str]:
    """Root endpoint"""
    return {"message": "Talaba-AI Backend API", "version": "1.0.0", "status": "running"}

@app.get("/api/health")
async def health_check() -> Dict[str, Any]:
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "talaba-ai-backend",
        "version": "1.0.0"
    }

# User Profile Endpoints
@app.post("/api/users/profile", response_model=UserProfile)
async def create_user_profile(profile: UserProfile) -> UserProfile:
    """Create or update user profile"""
    user_profiles[profile.id] = profile.model_dump()
    logger.info(f"Created profile for user: {profile.id}")
    return profile

@app.get("/api/users/profile/{user_id}", response_model=UserProfile)
async def get_user_profile(user_id: str, current_user: Optional[UserProfile] = Depends(get_current_user)) -> UserProfile:
    """Get user profile"""
    if user_id not in user_profiles:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    profile_data = user_profiles[user_id]
    return UserProfile(**profile_data)

@app.put("/api/users/profile/{user_id}", response_model=UserProfile)
async def update_user_profile(user_id: str, profile: UserProfile, current_user: Optional[UserProfile] = Depends(get_current_user)) -> UserProfile:
    """Update user profile"""
    if user_id not in user_profiles:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    profile.updated_at = datetime.utcnow()
    user_profiles[user_id] = profile.model_dump()
    logger.info(f"Updated profile for user: {user_id}")
    return profile

# Study Materials Endpoints
@app.get("/api/materials")
async def get_study_materials(subject: Optional[str] = None, difficulty: Optional[int] = None) -> List[StudyMaterial]:
    """Get study materials with filters"""
    materials = list(study_materials.values())
    
    if subject:
        materials = [m for m in materials if m["subject"].lower() == subject.lower()]
    
    if difficulty:
        materials = [m for m in materials if m["difficulty_level"] == difficulty]
    
    return [StudyMaterial(**m) for m in materials]

@app.post("/api/materials/generate")
async def generate_study_material(topic: str, subject: str, difficulty: int = 5) -> Dict[str, Any]:
    """Generate study material using AI"""
    try:
        material = await AIService.generate_study_material(topic, subject, difficulty)
        
        # Store in database
        material_id = f"mat_{len(study_materials) + 1}"
        material_obj = StudyMaterial(
            id=material_id,
            title=material["title"],
            content=material["content"],
            type=material["type"],
            subject=subject,
            difficulty_level=difficulty,
            created_by="ai_system"
        )
        
        study_materials[material_id] = material_obj.model_dump()
        
        return {
            "success": True,
            "material": material_obj.model_dump(),
            "generated_by": "AI"
        }
    except Exception as e:
        logger.error(f"Error generating study material: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate study material")

# Test Generation and Results
@app.post("/api/tests/generate")
async def generate_test(subject: str, difficulty: int = 5, count: int = 5) -> List[TestQuestion]:
    """Generate test questions using AI"""
    try:
        questions = await AIService.generate_test(subject, difficulty, count)
        logger.info(f"Generated {len(questions)} questions for {subject}")
        return questions
    except Exception as e:
        logger.error(f"Error generating test: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate test")

@app.post("/api/tests/submit")
async def submit_test_answers(test_data: Dict[str, Any]) -> Dict[str, Any]:
    """Submit test answers and get results"""
    try:
        user_id = test_data.get("user_id", "user_123")
        test_id = test_data.get("test_id", "test_001")
        answers = test_data.get("answers", [])
        
        # Mock test evaluation
        correct_count = 0
        total_questions = len(answers)
        
        # In real app, compare with correct answers
        for i, answer in enumerate(answers):
            # Mock: every 3rd answer is correct
            if i % 3 == 0:
                correct_count += 1
        
        score = int((correct_count / total_questions) * 100) if total_questions > 0 else 0
        
        # Store test result
        result_id = f"result_{len(test_results.get(user_id, [])) + 1}"
        result = TestResult(
            id=result_id,
            user_id=user_id,
            test_id=test_id,
            score=score,
            total_questions=total_questions,
            answers=answers
        )
        
        if user_id not in test_results:
            test_results[user_id] = []
        test_results[user_id].append(result.model_dump())
        
        return {
            "success": True,
            "score": score,
            "correct_answers": correct_count,
            "total_questions": total_questions,
            "percentage": score,
            "result_id": result_id
        }
    except Exception as e:
        logger.error(f"Error submitting test: {e}")
        raise HTTPException(status_code=500, detail="Failed to submit test")

# AI Chat Endpoint
@app.post("/api/ai/chat")
async def ai_chat(question: str, context: str = "") -> Dict[str, Any]:
    """AI chat endpoint for answering questions"""
    try:
        response = await AIService.answer_question(question, context)
        
        return {
            "success": True,
            "question": question,
            "answer": response["answer"],
            "steps": response["steps"],
            "confidence": response["confidence"],
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        logger.error(f"Error in AI chat: {e}")
        raise HTTPException(status_code=500, detail="Failed to get AI response")

# Analytics Endpoint
@app.get("/api/analytics/{user_id}")
async def get_user_analytics(user_id: str) -> Dict[str, Any]:
    """Get user learning analytics"""
    if user_id not in user_profiles:
        raise HTTPException(status_code=404, detail="User not found")
    
    user_tests = test_results.get(user_id, [])
    
    if not user_tests:
        return {
            "total_tests": 0,
            "average_score": 0,
            "improvement": 0,
            "recent_activity": []
        }
    
    scores = [test["score"] for test in user_tests]
    average_score = sum(scores) / len(scores) if scores else 0
    
    # Calculate improvement (last 3 vs previous 3)
    recent_scores = scores[-3:] if len(scores) >= 3 else scores
    previous_scores = scores[-6:-3] if len(scores) >= 6 else []
    
    improvement = 0
    if previous_scores:
        recent_avg = sum(recent_scores) / len(recent_scores)
        previous_avg = sum(previous_scores) / len(previous_scores)
        improvement = recent_avg - previous_avg
    
    return {
        "total_tests": len(user_tests),
        "average_score": round(average_score, 2),
        "improvement": round(improvement, 2),
        "recent_activity": [
            {
                "test_id": test["test_id"],
                "score": test["score"],
                "completed_at": test["completed_at"]
            }
            for test in user_tests[-5:]  # Last 5 tests
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=5000,
        reload=True,
        log_level="info"
    )