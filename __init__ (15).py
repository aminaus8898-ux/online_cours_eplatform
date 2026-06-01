from django.db import models
from django.conf import settings
from django.utils import timezone

class Course(models.Model):
    title = models.CharField(max_length=250, verbose_name="Titre du cours")
    description = models.TextField(verbose_name="Description")
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='courses_created',
        verbose_name="Enseignant"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='course_files/images/', null=True, blank=True, verbose_name="Image du cours")
    
    class Meta:
        verbose_name = 'Cours'
        verbose_name_plural = 'Cours'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    @property
    def total_chapters(self):
        return self.chapters.count()

class Chapter(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='chapters',
        verbose_name="Cours"
    )
    title = models.CharField(max_length=250, verbose_name="Titre du chapitre")
    description = models.TextField(blank=True, verbose_name="Description")
    order = models.PositiveIntegerField(default=0, verbose_name="Ordre")
    pdf_file = models.FileField(upload_to='course_files/pdfs/', null=True, blank=True, verbose_name="Fichier PDF")
    image = models.ImageField(upload_to='course_files/images/', null=True, blank=True, verbose_name="Image")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Chapitre'
        verbose_name_plural = 'Chapitres'
        ordering = ['order']
    
    def __str__(self):
        return f"{self.course.title} - {self.title}"

class Quiz(models.Model):
    chapter = models.OneToOneField(
        Chapter,
        on_delete=models.CASCADE,
        related_name='quiz',
        verbose_name="Chapitre"
    )
    title = models.CharField(max_length=250, verbose_name="Titre du quiz")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Quiz'
        verbose_name_plural = 'Quiz'
    
    def __str__(self):
        return f"Quiz: {self.title}"

class Question(models.Model):
    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name='questions',
        verbose_name="Quiz"
    )
    text = models.TextField(verbose_name="Question")
    option1 = models.CharField(max_length=250, verbose_name="Option 1")
    option2 = models.CharField(max_length=250, verbose_name="Option 2")
    option3 = models.CharField(max_length=250, verbose_name="Option 3")
    option4 = models.CharField(max_length=250, verbose_name="Option 4")
    correct_answer = models.PositiveSmallIntegerField(
        choices=[(1, 'Option 1'), (2, 'Option 2'), (3, 'Option 3'), (4, 'Option 4')],
        verbose_name="Réponse correcte"
    )
    
    class Meta:
        verbose_name = 'Question'
        verbose_name_plural = 'Questions'
    
    def __str__(self):
        return self.text[:50]

class Enrollment(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='enrollments',
        verbose_name="Étudiant"
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments',
        verbose_name="Cours"
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False, verbose_name="Terminé")
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Inscription'
        verbose_name_plural = 'Inscriptions'
        unique_together = ['student', 'course']
    
    def __str__(self):
        return f"{self.student.username} - {self.course.title}"
    
    @property
    def progress_percentage(self):
        total = self.course.total_chapters
        if total == 0:
            return 0
        completed = self.chapter_progress.filter(completed=True).count()
        return round((completed / total) * 100)
    
    def check_completion(self):
        if self.progress_percentage == 100:
            self.completed = True
            self.completed_at = timezone.now()
            self.save()

class ChapterProgress(models.Model):
    enrollment = models.ForeignKey(
        Enrollment,
        on_delete=models.CASCADE,
        related_name='chapter_progress',
        verbose_name="Inscription"
    )
    chapter = models.ForeignKey(
        Chapter,
        on_delete=models.CASCADE,
        verbose_name="Chapitre"
    )
    completed = models.BooleanField(default=False, verbose_name="Complété")
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Progression chapitre'
        verbose_name_plural = 'Progression chapitres'
        unique_together = ['enrollment', 'chapter']
    
    def __str__(self):
        return f"{self.enrollment.student.username} - {self.chapter.title}"

class QuizAttempt(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="Étudiant"
    )
    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        verbose_name="Quiz"
    )
    score = models.FloatField(verbose_name="Score (%)")
    attempted_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Tentative quiz'
        verbose_name_plural = 'Tentatives quiz'
    
    def __str__(self):
        return f"{self.student.username} - {self.quiz.title} - {self.score}%"