from django import views
from django.urls import path
from posts.views import add_comment, feed_view, follow_unfollow, like_comment, like_post, profile_view, reply_to_comment

urlpatterns = [
    path('', feed_view, name='feed'),
    path("profile/<str:username>/", profile_view, name="profile"),
    path('like/<int:post_id>/', like_post, name='like_post'),
    path('post/<int:post_id>/comment/', add_comment, name='add_comment'),
    path('comment/<int:comment_id>/reply/', reply_to_comment, name='reply_to_comment'),
    path('comment/<int:comment_id>/like/', like_comment, name='like_comment'),
    path('profile/<str:username>/follow/', follow_unfollow, name='follow_unfollow'),
]