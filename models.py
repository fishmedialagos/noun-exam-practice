from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)  # Matric No for students
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    full_name = db.Column(db.String(150))
    matric_no = db.Column(db.String(50), unique=True)
    role = db.Column(db.String(20), default='student')
    faculty = db.Column(db.String(100))
    # Optional WhatsApp contact and explicit daily reminder consent.
    whatsapp_number = db.Column(db.String(20))
    whatsapp_reminders_enabled = db.Column(db.Boolean, nullable=False, default=False)
    whatsapp_reminder_time = db.Column(db.String(5), nullable=False, default='08:00')
    whatsapp_opted_in_at = db.Column(db.DateTime)
    whatsapp_opted_out_at = db.Column(db.DateTime)
    whatsapp_reminder_last_sent = db.Column(db.String(10))  # YYYY-MM-DD in the student's reminder timezone
    email_reminders_enabled = db.Column(db.Boolean, nullable=False, default=False)
    email_reminder_time = db.Column(db.String(5), nullable=False, default='08:00')
    email_reminder_last_sent = db.Column(db.String(10))
    onboarding_done = db.Column(db.Boolean, nullable=False, default=False)
    email_verified = db.Column(db.Boolean, nullable=False, default=True)
    semester_registered = db.Column(db.Boolean)
    current_semester_confirmed = db.Column(db.Boolean, nullable=False, default=False)
    programme = db.Column(db.String(150))
    level = db.Column(db.String(20))
    semester_label = db.Column(db.String(30))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    attempts = db.relationship('Attempt', backref='student', lazy='dynamic')
    created_exams = db.relationship('Exam', backref='creator', lazy='dynamic')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        return self.role == 'admin'
    
    def is_teacher(self):
        return self.role in ['teacher', 'admin']
    
    def __repr__(self):
        return f'<User {self.username}>'


class Exam(db.Model):
    __tablename__ = 'exams'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    course_code = db.Column(db.String(20))
    faculty = db.Column(db.String(100))
    credit_units = db.Column(db.Integer, default=2)  # 2 or 3 credit units
    duration_minutes = db.Column(db.Integer, default=60)
    total_questions = db.Column(db.Integer, default=0)
    is_published = db.Column(db.Boolean, default=True)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    questions = db.relationship('Question', backref='exam', lazy='dynamic', cascade='all, delete-orphan')
    attempts = db.relationship('Attempt', backref='exam', lazy='dynamic')
    
    def __repr__(self):
        return f'<Exam {self.title}>'


class Question(db.Model):
    __tablename__ = 'questions'
    
    id = db.Column(db.Integer, primary_key=True)
    exam_id = db.Column(db.Integer, db.ForeignKey('exams.id'), nullable=False)
    question_text = db.Column(db.Text, nullable=False)
    question_type = db.Column(db.String(20), default='mcq')  # mcq or fill
    option_a = db.Column(db.String(500))
    option_b = db.Column(db.String(500))
    option_c = db.Column(db.String(500))
    option_d = db.Column(db.String(500))
    correct_answer = db.Column(db.String(200), nullable=False)
    explanation = db.Column(db.Text)
    order = db.Column(db.Integer, default=0)
    
    def __repr__(self):
        return f'<Question {self.id}>'


class Attempt(db.Model):
    __tablename__ = 'attempts'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    exam_id = db.Column(db.Integer, db.ForeignKey('exams.id'), nullable=False)
    score = db.Column(db.Integer, default=0)
    total_questions = db.Column(db.Integer, default=0)
    percentage = db.Column(db.Float, default=0.0)
    answers = db.Column(db.Text)
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)
    time_taken_seconds = db.Column(db.Integer)
    
    def __repr__(self):
        return f'<Attempt {self.id}>'


class StudyCourse(db.Model):
    __tablename__ = 'study_courses'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    course_code = db.Column(db.String(30), nullable=False)
    course_title = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    tasks = db.relationship('StudyTask', backref='study_course', lazy='dynamic', cascade='all, delete-orphan')


class StudyTask(db.Model):
    __tablename__ = 'study_tasks'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    study_course_id = db.Column(db.Integer, db.ForeignKey('study_courses.id'), nullable=False)
    title = db.Column(db.String(250), nullable=False)
    notes = db.Column(db.Text)
    due_date = db.Column(db.Date)
    duration_minutes = db.Column(db.Integer, default=30)
    completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class StudyUnitProgress(db.Model):
    __tablename__ = 'study_unit_progress'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    study_course_id = db.Column(db.Integer, db.ForeignKey('study_courses.id'), nullable=False, index=True)
    unit_number = db.Column(db.Integer, nullable=False)
    completed = db.Column(db.Boolean, default=False, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    __table_args__ = (db.UniqueConstraint('user_id', 'study_course_id', 'unit_number', name='uq_student_course_unit'),)


class UnitReadingProgress(db.Model):
    """Per-student progress through the original reading material for a unit."""
    __tablename__ = 'unit_reading_progress'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    study_course_id = db.Column(db.Integer, db.ForeignKey('study_courses.id'), nullable=False, index=True)
    unit_number = db.Column(db.Integer, nullable=False)
    progress_percent = db.Column(db.Integer, default=0, nullable=False)
    completed = db.Column(db.Boolean, default=False, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    __table_args__ = (db.UniqueConstraint('user_id', 'study_course_id', 'unit_number', name='uq_unit_reading_student_course_unit'),)


class UnitTmaBank(db.Model):
    __tablename__ = 'unit_tma_banks'
    id = db.Column(db.Integer, primary_key=True)
    course_code = db.Column(db.String(20), nullable=False, index=True)
    unit_number = db.Column(db.Integer, nullable=False)
    questions_json = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    __table_args__ = (db.UniqueConstraint('course_code', 'unit_number', name='uq_tma_bank_course_unit'),)


class UnitAssessmentAttempt(db.Model):
    __tablename__ = 'unit_assessment_attempts'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    study_course_id = db.Column(db.Integer, db.ForeignKey('study_courses.id'), nullable=False, index=True)
    unit_number = db.Column(db.Integer, nullable=False)
    questions_json = db.Column(db.Text, nullable=False)
    answers_json = db.Column(db.Text)
    score = db.Column(db.Integer, default=0)
    total_questions = db.Column(db.Integer, default=0)
    percentage = db.Column(db.Float, default=0.0)
    passed = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)


class CourseMaterialReview(db.Model):
    """Admin review status for an uploaded course PDF and its extracted unit outline."""
    __tablename__ = 'course_material_reviews'
    id = db.Column(db.Integer, primary_key=True)
    course_code = db.Column(db.String(30), unique=True, nullable=False, index=True)
    status = db.Column(db.String(20), nullable=False, default='pending')  # pending, approved, needs_revision
    admin_note = db.Column(db.Text)
    reviewed_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    reviewed_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    reviewer = db.relationship('User', foreign_keys=[reviewed_by])


class LearningContentDraft(db.Model):
    """AI-assisted study guides and unit question banks awaiting academic review."""
    __tablename__ = 'learning_content_drafts'
    id = db.Column(db.Integer, primary_key=True)
    course_code = db.Column(db.String(30), nullable=False, index=True)
    unit_number = db.Column(db.Integer, nullable=False)
    unit_title = db.Column(db.String(250))
    content_type = db.Column(db.String(30), nullable=False)  # study_guide or question_bank
    content_json = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), nullable=False, default='draft', index=True)  # draft, approved, rejected
    admin_note = db.Column(db.Text)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    reviewed_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    reviewed_at = db.Column(db.DateTime)
    creator = db.relationship('User', foreign_keys=[created_by])
    reviewer = db.relationship('User', foreign_keys=[reviewed_by])
    __table_args__ = (db.Index('ix_learning_content_course_unit_type', 'course_code', 'unit_number', 'content_type'),)

class StudyTutorMessage(db.Model):
    """A student's AI tutor conversation, scoped to one course unit."""
    __tablename__ = 'study_tutor_messages'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    study_course_id = db.Column(db.Integer, db.ForeignKey('study_courses.id'), nullable=False, index=True)
    unit_number = db.Column(db.Integer, nullable=False, index=True)
    role = db.Column(db.String(20), nullable=False)  # user or assistant
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)

    __table_args__ = (db.Index('ix_study_tutor_student_course_unit', 'user_id', 'study_course_id', 'unit_number'),)

class UnitFlashcard(db.Model):
    """A student's generated flashcard for one accessible course unit."""
    __tablename__ = 'unit_flashcards'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    study_course_id = db.Column(db.Integer, db.ForeignKey('study_courses.id'), nullable=False, index=True)
    unit_number = db.Column(db.Integer, nullable=False, index=True)
    front = db.Column(db.Text, nullable=False)
    back = db.Column(db.Text, nullable=False)
    interval_days = db.Column(db.Float, nullable=False, default=0.0)
    ease_factor = db.Column(db.Float, nullable=False, default=2.5)
    repetitions = db.Column(db.Integer, nullable=False, default=0)
    review_count = db.Column(db.Integer, nullable=False, default=0)
    due_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, index=True)
    last_reviewed_at = db.Column(db.DateTime)
    last_rating = db.Column(db.String(10))
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (db.Index(
        'ix_unit_flashcard_student_course_unit_due',
        'user_id', 'study_course_id', 'unit_number', 'due_at'
    ),)



class TheoryPaper(db.Model):
    """Persistent POP theory paper cache (survives Render restarts)."""
    __tablename__ = 'theory_papers'
    id = db.Column(db.Integer, primary_key=True)
    course_code = db.Column(db.String(30), unique=True, nullable=False, index=True)
    questions_json = db.Column(db.Text, nullable=False)
    version = db.Column(db.Integer, nullable=False, default=13)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
