from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.base_user import BaseUserManager
from django.utils.translation import gettext_lazy as _


class CustomUserManager(BaseUserManager):
    """
    Custom manager pour interragir avec le CustomUser"""

    def create_user(self, email, password, **extra_fields):
        """Permet de creer un utilisateur"""
        if not email:
            raise ValueError(_("L'adresse email doit être renseignée."))
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password) # Hache le mot de passe de façon sécurisée
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('Le SuperUtilisateur doit avoir is_staff=True.'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('Le SuperUtilisateur doit avoir is_superuser=True.'))

        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractUser):
    """
    Modèle utilisateur personnalisé qui étend AbstractUser
    en ajoutant des champs supplémentaires.

    IMPORTANT : Dans un premier temps, nous ne supprimons PAS le champ 'username'.
    L'authentification se fera toujours avec le nom d'utilisateur par défaut.
    """
    # 1. On ne touche pas au champ 'username' hérité de AbstractUser.
    #    Il reste l'identifiant principal.
    username = None

    # 2. On peut si on le souhaite rendre le champ email obligatoire et unique,
    #    même si ce n'est pas le champ de connexion. C'est une bonne pratique.
    email = models.EmailField(_('adresse email'), unique=True, blank=False)
    email_verified = models.BooleanField(default=False)

    # 3. ON NE TOUCHE PAS à USERNAME_FIELD ni à REQUIRED_FIELDS pour l'instant.

    # 4. On ajoute nos champs personnalisés.
    phone_number = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        help_text="Numéro de téléphone optionnel de l'utilisateur."
    )
    date_of_birth = models.DateField(
        blank=True,
        null=True,
        verbose_name="Date de naissance"
    )

    class EmailVisibility(models.TextChoices):
        NOBODY = 'NO', 'Personne'
        FRIENDS = 'FR', 'Amis seulement'
        EVERYONE = 'EV', 'Tout le monde'

    email_visibility = models.CharField(
    max_length = 2,
    choices = EmailVisibility.choices,
    default = EmailVisibility.FRIENDS,
    help_text = "Définit qui peut voir l'adresse email de cet utilisateur."
    )
    #email_visibility = models.CharField(choices=models.TextChoices["Personne (Nobody)", "Amis seulement (Friends Only)", "Tout le monde (Everyone)"])


    # On indique à Django que l'email est le nouvel identifiant de connexion
    USERNAME_FIELD = 'email'

    # REQUIRED_FIELDS est vide car l'email et le mot de passe sont requis par défaut
    REQUIRED_FIELDS = []

    # On lie notre modèle à notre nouveau gestionnaire
    objects = CustomUserManager()

    # --- DEBUT DES NOUVEAUX CHAMPS ---
    class SubscriptionChoices(models.TextChoices):
        FREE = 'FR', 'Gratuit'
        PREMIUM = 'PR', 'Premium'
        ENTERPRISE = 'EN', 'Entreprise'

    class AccountStatusChoices(models.TextChoices):
        ACTIVE = 'AC', 'Actif'
        UNPAID = 'UP', 'Impayé'
        SUSPENDED = 'SU', 'Suspendu'

    subscription_type = models.CharField(
        max_length=2,
        choices=SubscriptionChoices.choices,
        default=SubscriptionChoices.FREE
    )

    account_status = models.CharField(
        max_length=2,
        choices=AccountStatusChoices.choices,
        default=AccountStatusChoices.ACTIVE
    )
    # --- FIN DES NOUVEAUX CHAMPS ---

    def __str__(self):
        return self.email







