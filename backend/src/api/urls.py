from django.urls import path

from api.views import index, tag_views, product_views, producttag_views, architecture_views

urlpatterns = [
    path('', index.get_index, name='index'),

    # TAGS
    path('tags/', tag_views.get_tags, name='get_tags'),
    path('tags/<int:tag_id>/', tag_views.get_tag_by_id, name='get_tag_by_id'),
    path('tags/create/', tag_views.create_tag, name='create_tag'),
    path('tags/<int:tag_id>/update/', tag_views.update_tag, name='update_tag'),
    path('tags/<int:tag_id>/delete/', tag_views.delete_tag, name='delete_tag'),
    path('tags/<int:tag_id>/undelete/', tag_views.undelete_tag, name='undelete_tag'),

    # PRODUCTS
    path('products/', product_views.get_products, name='get_products'),
    path('products/<int:product_id>/', product_views.get_product_by_id, name='get_product_by_id'),
    path('products/create/', product_views.create_product, name='create_product'),
    path('products/<int:product_id>/update/', product_views.update_product, name='update_product'),
    path('products/<int:product_id>/delete/', product_views.delete_product, name='delete_product'),
    path('products/<int:product_id>/undelete/', product_views.undelete_product, name='undelete_product'),

    # PRODUCT TAGS
    path('producttags/', producttag_views.get_producttags, name='get_producttags'),
    path('producttags/<int:product_id>/<int:tag_id>/', producttag_views.get_producttag_by_id, name='get_producttags_by_id'),
    path('producttags/create/', producttag_views.create_producttag, name='create_producttag'),
    path('producttags/update/<int:product_id>/<int:tag_id>/', producttag_views.update_producttag, name='update_producttag'),

    # ARCHITECTURE
    path('architecture/', architecture_views.get_architectures, name='get_architectures'),
    path('architecture/<int:architecture_id>/', architecture_views.get_architecture_by_id, name='get_architecture_by_id'),
    path('architecture/create', architecture_views.create_architecture, name='get_architectures'),
    path('architecture/<int:architecture_id>/update/', architecture_views.update_architecture, name='update_architecture'),
    path('architecture/<int:architecture_id>/delete/', architecture_views.delete_architecture, name='delete_architecture'),
    path('architecture/<int:architecture_id>/patch/', architecture_views.undelete_architecture, name='undelete_architecture'),

    

]
