from django.shortcuts import render, get_object_or_404

from django.http import Http404

from .models import Source

def curves_list(request):
    curves = Source.objects.all()
    
    return render(
        request,
        'curves/list.djhtml',
        {'curves': curves }
    )


def curve_detail(request, id):
    curve = get_object_or_404(
        Source,
        id = id,
        status = Source.Status.PUBLISHED
    )
    return render(
        request,
        'curves/detail.djhtml',
        {'curve': curve}
    )