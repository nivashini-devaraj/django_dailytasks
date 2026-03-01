from django.urls import path
from .views import GenerateAPIKeyView, TestAuthView

urlpatterns = [
    path('generate-api-key/', GenerateAPIKeyView.as_view(), name='generate-api-key'),
]

from .views import EditorOnlyView

urlpatterns = [
    path('generate-api-key/', GenerateAPIKeyView.as_view(), name='generate-api-key'),
    path('editor-only/', EditorOnlyView.as_view(), name='editor-only'),
    path('test-auth/', TestAuthView.as_view()),
]
