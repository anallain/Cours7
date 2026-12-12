from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from rest_framework import generics, status
from rest_framework.response import Response
#from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly

#from .serializers import PasswordResetRequestSerializer, PasswordResetConfirmSerializer, MyTokenObtainPairSerializer, UserListSerializer
from .serializers import PasswordResetRequestSerializer, PasswordResetConfirmSerializer, UserListSerializer

# Bonne pratique pour récupérer le modèle défini dans settings.AUTH_USER_MODEL
User = get_user_model() 

class RequestPasswordResetEmailView(generics.GenericAPIView):
    serializer_class = PasswordResetRequestSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        user = User.objects.filter(email=email).first()

        if user:
            # Encoder l'ID de l'utilisateur en base64 (rend l'ID "URL-safe")
            uidb64 = urlsafe_base64_encode(force_bytes(user.id))
            # Générer le token cryptographique
            token = PasswordResetTokenGenerator().make_token(user)

            # Construire l'URL pointant vers la route de votre app REACT
            # En production, ce domaine serait chargé depuis votre fichier .env
            reset_url = f"http://localhost:3000/reset-password?uidb64={uidb64}&token={token}"

            # Simuler l'envoi d'email dans la console pour l'exercice
            print(f"\n--- EMAIL DE REINITIALISATION ENVOYE A {user.email} ---")
            print(f"Lien pour React : {reset_url}")
            print("-------------------------------------------------------\n")

        # Renvoyer une réponse générique pour des raisons de sécurité (Opacité)
        return Response(
            {"message": "Si un compte est associé à cet email, vous recevrez des instructions."},
            status=status.HTTP_200_OK
        )


class PasswordResetConfirmView(generics.GenericAPIView):
    serializer_class = PasswordResetConfirmSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        uidb64 = serializer.validated_data['uidb64']
        token = serializer.validated_data['token']
        password = serializer.validated_data['password']

        try:
            # 1. Décoder l'ID utilisateur reçu de React
            user_id = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(id=user_id)

            # 2. Vérifier la validité du token
            if not PasswordResetTokenGenerator().check_token(user, token):
                return Response(
                    {'error': 'Le lien de réinitialisation est invalide ou a expiré.'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )

            # 3. Changer le mot de passe


            try :
                validate_password(password, user)
            except ValidationError as e:
                return Response({'error': e.messages}, status=status.HTTP_400_BAD_REQUEST)

            user.set_password(password)
            user.save()

            return Response(
                {'message': 'Le mot de passe a été réinitialisé avec succès.'}, 
                status=status.HTTP_200_OK
            )

        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            # Intercepte toute erreur de décodage ou un utilisateur inexistant
            return Response(
                {'error': 'Lien de réinitialisation invalide.'}, 
                status=status.HTTP_400_BAD_REQUEST
            )


'''class MyTokenObtainPairView(TokenObtainPairView):
    """
    Vue personnalisée pour l'obtention de token qui utilise notre serializer personnalisé
    pour inclure des informations supplémentaires dans le token.
    """
    serializer_class = MyTokenObtainPairSerializer'''



class UserListView(generics.ListAPIView):
    """
    Vue pour afficher la liste des utilisateurs avec leur id, email et numéro de téléphone
    """
    queryset = User.objects.all()
    serializer_class = UserListSerializer
    #permission_classes = [IsAdminUser]
    