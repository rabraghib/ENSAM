from datetime import date

from django.http import HttpResponse
from django.shortcuts import render

from maBoutique.form import ArticleForm
from maBoutique.models import Article



def home(request):
    # return HttpResponse('<html><body><p>Bienvenue!</p></body></html>')
    context = {
        'current_date': date.today(),
    }
    return render(request, 'accueil.html', context)

def article_list(request):
    articles = Article.objects.all()
    context = {'articles': articles}
    return render(request, "article_list.html", context)

def article_detail(request, id):
    article = Article.objects.get(id=id)
    context = {'article_detail': article}
    return render(request, 'article_detail.html', context)

def article_delete(request, id):
    article = Article.objects.get(id=id)
    article.delete()
    return article_list(request)

def articleForm(request):
    if request.method == "POST":
        form = ArticleForm(request.POST or None)
        if form.is_valid():
            # titre = form.cleaned_data['titre']
            # description = form.cleaned_data['description']
            form.save()
            return article_list(request)
    else:
        form = ArticleForm()
        return render(request, 'form.html', locals())