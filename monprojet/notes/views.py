from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from django.http import JsonResponse

from .models import Note
from .serializers import NoteSerializer
from .permissions import IsOwnerOrReadOnly, HasActiveAccountStatus, HasNoteCreationQuota, IsEnterpriseSubscriber, IsEmailVerified, IsOwnerOrModerator


class NoteViewSet(viewsets.ModelViewSet):
    #permission_classes = [IsAuthenticated, HasActiveAccountStatus, IsEmailVerified, HasNoteCreationQuota]
    permission_classes = [IsAuthenticated, IsOwnerOrModerator]
    serializer_class = NoteSerializer

    def get_queryset(self):
        """
        Cette méthode est surchargée pour retourner uniquement les notes
        appartenant à l'utilisateur actuellement authentifié.
        C'est la méthode standard pour implémenter le filtrage au niveau des listes.
        """
        user = self.request.user
        return Note.objects.filter(owner=user)

    # Nous allons surcharger cette méthode pour que l'owner soit défini automatiquement
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class NoteAnalyticsView(APIView):
    permission_classes = [IsAuthenticated, IsEnterpriseSubscriber]

    def get(self, request):
        # Logique (simplifiée) pour générer des statistiques pour l'utilisateur
        note_count = Note.objects.filter(owner=request.user).count()
        # ... autres calculs
        analytics_data = {
            'user_email': request.user.email,
            'total_notes': note_count,
            'subscription_level': request.user.get_subscription_type_display()
        }
        return Response(analytics_data)


def railway_test(request):
    """Une vue simple pour valider le déploiement sur Railway."""
    return JsonResponse({"message": "API déployée avec succès sur Railway !"})


def health_check(request):
    """Une vue simple qui renvoie un statut de succès."""
    return JsonResponse({"status": "ok", "message": "API is healthy"})


def trigger_error(request):
    """Une vue conçue pour créer une erreur 500."""
    # Cette ligne va inévitablement provoquer une erreur
    division_by_zero = 1 / 0
    return JsonResponse({"this": "will never be returned"})



