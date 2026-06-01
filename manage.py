{% extends 'base/base.html' %}

{% block title %}{{ quiz.title }}{% endblock %}

{% block content %}
<div class="container py-5">
    <div class="row justify-content-center">
        <div class="col-md-8">
            <div class="card">
                <div class="card-header bg-warning">
                    <h2 class="mb-0">{{ quiz.title }}</h2>
                    <small>Chapitre : {{ quiz.chapter.title }}</small>
                </div>
                <div class="card-body">
                    {% if previous_attempt %}
                        <div class="alert alert-info">
                            <h5>Dernière tentative</h5>
                            <p>Score : <strong>{{ previous_attempt.score }}%</strong></p>
                            <p>Date : {{ previous_attempt.attempted_at|date:"d/m/Y H:i" }}</p>
                        </div>
                    {% endif %}
                    
                    <form method="post">
                        {% csrf_token %}
                        {% for question in questions %}
                            <div class="card mb-3">
                                <div class="card-body">
                                    <h5>Question {{ forloop.counter }}</h5>
                                    <p>{{ question.text }}</p>
                                    <div class="form-check">
                                        <input class="form-check-input" type="radio" name="question_{{ question.id }}" value="1" id="q{{ question.id }}_1">
                                        <label class="form-check-label" for="q{{ question.id }}_1">{{ question.option1 }}</label>
                                    </div>
                                    <div class="form-check">
                                        <input class="form-check-input" type="radio" name="question_{{ question.id }}" value="2" id="q{{ question.id }}_2">
                                        <label class="form-check-label" for="q{{ question.id }}_2">{{ question.option2 }}</label>
                                    </div>
                                    <div class="form-check">
                                        <input class="form-check-input" type="radio" name="question_{{ question.id }}" value="3" id="q{{ question.id }}_3">
                                        <label class="form-check-label" for="q{{ question.id }}_3">{{ question.option3 }}</label>
                                    </div>
                                    <div class="form-check">
                                        <input class="form-check-input" type="radio" name="question_{{ question.id }}" value="4" id="q{{ question.id }}_4">
                                        <label class="form-check-label" for="q{{ question.id }}_4">{{ question.option4 }}</label>
                                    </div>
                                </div>
                            </div>
                        {% endfor %}
                        <button type="submit" class="btn btn-success w-100">Soumettre les réponses</button>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}