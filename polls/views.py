from django.db.models import F
from django.http import HttpResponse, Http404, HttpResponseRedirect
from django.shortcuts import render, get_object_or_404
from django.template import loader
from django.urls import reverse
from django.views import generic
from polls.models import Question


# def index(request):
#     # latest_question_list = Question.objects.all()
#     # output =", " .join(question.question_text for question in latest_question_list)
#     # return HttpResponse(output)
#     # latest_question_list = Question.objects.order_by("-pub_date")
#     # template = loader.get_template("polls/index.html")
#     # context={"latest_question_list":latest_question_list}
#     # return HttpResponse(template.render(context,request))
#     latest_question_list = Question.objects.order_by("pub_date")
#     context = {"latest_question_list" : latest_question_list}
#     return render(request, "polls/index.html", context)

class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"
    queryset = Question.objects.order_by('-pub_date')

# def detail(request, question_id):
#     question = get_object_or_404(Question , pk = question_id)
#     return render(request, "polls/detail.html", {"question": question})
#     # response = f"Detail {question_id}"
#     # return HttpResponse(response)

    # try:
    #     question = Question.objects.get(pk = question_id)
    # except Question.DoesNotExist:
    #     raise Http404("Question does not exist")
    # return render(request, "polls/detail.html", {"question" : question})
class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"
    context_object_name = "question"

# def results(request, question_id):
#   question = get_object_or_404(Question, pk=question_id)
#   return render(request, "polls/results.html", {"question": question})
class ResultView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"

def vote(request, question_id):
    # response = f"Vote {question_id}"
    # return HttpResponse(response)
    question = get_object_or_404(Question, pk=question_id)
    choice_id = request.POST['choice']
    selected_choice = question.choice_set.get(id = choice_id)
    selected_choice.votes += F("votes") + 1
    selected_choice.save()
    return HttpResponseRedirect(reverse("polls:results", args=(question_id,)))