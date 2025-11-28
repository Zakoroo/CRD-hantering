from django.urls import path

from .views import (
    get_all_tags,
    get_tag_by_id,
    create_tag,
    update_tag,
    delete_tag
)


urlpatterns = [
    path('tags/', get_all_tags, name='get_tags'),
    path('tags/<int:tag_id>/', get_tag_by_id, name='get_tag_by_id'),
    path('tags/create/', create_tag, name='create_tag'),
    path('tags/<int:tag_id>/update/', update_tag, name='update_tag'),
    path('tags/<int:tag_id>/delete/', delete_tag, name='delete_tag'),
]