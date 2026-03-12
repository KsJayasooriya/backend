from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Report, ReportCategory
from .serializers import ReportSerializer, ReportCategorySerializer
from .ai_translation import translate_report

class ReportCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ReportCategory.objects.all()
    serializer_class = ReportCategorySerializer
    permission_classes = [permissions.AllowAny]

class ReportViewSet(viewsets.ModelViewSet):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'], permission_classes=[permissions.AllowAny])
    def translate(self, request, pk=None):
        report = self.get_object()
        target_language = request.data.get('target_language', 'English')
        
        result = translate_report(
            subject=report.subject,
            description=report.description,
            target_language=target_language
        )
        
        if "error" in result:
            return Response(result, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
        return Response({
            "original_subject": report.subject,
            "original_description": report.description,
            "target_language": target_language,
            "translated_subject": result.get("translated_subject", ""),
            "translated_description": result.get("translated_description", "")
        })
