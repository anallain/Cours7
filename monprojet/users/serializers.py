from rest_framework import serializers
#from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import CustomUser


class PasswordResetRequestSerializer(serializers.Serializer):
    """
    Valide simplement que le champ email est bien fourni par React.
    """
    email = serializers.EmailField(required=True)


class PasswordResetConfirmSerializer(serializers.Serializer):
    """
    Attend les 3 éléments nécessaires envoyés par le formulaire React
    pour confirmer la réinitialisation.
    """
    uidb64 = serializers.CharField(required=True)
    token = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)


"""class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom claims
        token['email'] = user.email
        token['phone_number'] = user.phone_number

        # ... vous pouvez ajouter n'importe quel champ de votre modèle CustomUser ici

        return token"""


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'phone_number', 'is_staff'] # Ajout de is_staff pour vérification


