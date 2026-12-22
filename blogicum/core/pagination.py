from django.core.paginator import Paginator

from .constants import POSTS_BY_PAGE


def paginate_posts(request, posts):
    paginator = Paginator(posts, POSTS_BY_PAGE)
    return paginator.get_page(request.GET.get('page'))
