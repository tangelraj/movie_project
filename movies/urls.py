# movies/urls.py
from rest_framework.routers import DefaultRouter
from .views import MovieViewSet, ReviewViewSet, GenreViewSet, ActorViewSet

router = DefaultRouter()
router.register("movies", MovieViewSet)
router.register("reviews", ReviewViewSet)
router.register("genres", GenreViewSet)
router.register("actors", ActorViewSet)   # 👈 Add this

urlpatterns = router.urls
