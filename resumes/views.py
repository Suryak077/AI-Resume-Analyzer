from django.shortcuts import render

# Create your views here.
from rest_framework.generics import CreateAPIView
from .models import Resume
from .serializers import ResumeSerializer
from rest_framework.parsers import MultiPartParser, FormParser
class ResumeUploadView(CreateAPIView):
    queryset = Resume.objects.all()
    serializer_class = ResumeSerializer
   
    parser_classes = (MultiPartParser, FormParser)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        from rest_framework.parsers import MultiPartParser, FormParser
